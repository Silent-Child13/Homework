from flask import Blueprint, jsonify, request

from app import db
from app.models.project import Project
from app.utils.filters import apply_filters_and_sort, paginate
from app.utils.validation import parse_project_input

bp = Blueprint("projects", __name__, url_prefix="/api/projects")


@bp.route("/", methods=["GET"])
def list_projects():
    """List all projects with optional filtering, sorting, and pagination.
    ---
    tags:
      - projects
    parameters:
      - name: search
        in: query
        type: string
        description: Search substring in name or description
      - name: technology
        in: query
        type: string
        description: Filter by technology
      - name: sort_by
        in: query
        type: string
        enum: [name, start_date, end_date]
        default: name
      - name: sort_order
        in: query
        type: string
        enum: [asc, desc]
        default: asc
      - name: page
        in: query
        type: integer
        default: 1
      - name: per_page
        in: query
        type: integer
        default: 10
    responses:
      200:
        description: Paginated list of projects
    """
    query = apply_filters_and_sort(Project.query, request.args)
    return jsonify(paginate(query, request.args))


@bp.route("/", methods=["POST"])
def create_project():
    """Create a new project.
    ---
    tags:
      - projects
    parameters:
      - in: body
        name: body
        required: true
        schema:
          required: [name, description, technologies, start_date]
          properties:
            name:
              type: string
              example: My Project
            description:
              type: string
              example: A short description
            technologies:
              type: string
              example: Python,Flask
            start_date:
              type: string
              example: "2024-01-01"
            end_date:
              type: string
              example: "2024-12-31"
    responses:
      201:
        description: Project created
      400:
        description: Validation error
    """
    data, error = parse_project_input(request.get_json(silent=True) or {})
    if error:
        return jsonify({"error": error}), 400

    project = Project(**data)
    db.session.add(project)
    db.session.commit()

    return jsonify(project.to_dict()), 201


@bp.route("/<int:project_id>", methods=["GET"])
def get_project(project_id):
    """Retrieve a single project by ID.
    ---
    tags:
      - projects
    parameters:
      - name: project_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Project found
      404:
        description: Project not found
    """
    project = db.session.get(Project, project_id)
    if project is None:
        return jsonify({"error": "Project not found"}), 404

    return jsonify(project.to_dict())


@bp.route("/<int:project_id>", methods=["DELETE"])
def delete_project(project_id):
    """Delete a project by ID.
    ---
    tags:
      - projects
    parameters:
      - name: project_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Project deleted
      404:
        description: Project not found
    """
    project = db.session.get(Project, project_id)
    if project is None:
        return jsonify({"error": "Project not found"}), 404

    db.session.delete(project)
    db.session.commit()

    return "", 204
