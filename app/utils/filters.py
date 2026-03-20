from sqlalchemy import or_

from app.models.project import Project

SORTABLE_FIELDS = {"name", "start_date", "end_date"}
DEFAULT_PER_PAGE = 10
MAX_PER_PAGE = 100


def apply_filters_and_sort(query, args):
    """Apply search, technology filter, and sorting to a Project query."""
    search = args.get("search")
    if search:
        query = query.filter(
            or_(
                Project.name.ilike(f"%{search}%"),
                Project.description.ilike(f"%{search}%"),
            )
        )

    technology = args.get("technology")
    if technology:
        query = query.filter(Project.technologies.ilike(f"%{technology}%"))

    sort_by = args.get("sort_by", "name")
    if sort_by not in SORTABLE_FIELDS:
        sort_by = "name"

    sort_column = getattr(Project, sort_by)
    if args.get("sort_order", "asc") == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    return query


def paginate(query, args):
    """Paginate a query and return a structured result dict."""
    page = max(1, int(args.get("page", 1)))
    per_page = min(int(args.get("per_page", DEFAULT_PER_PAGE)), MAX_PER_PAGE)

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    return {
        "items": [p.to_dict() for p in pagination.items],
        "total": pagination.total,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "pages": pagination.pages,
    }
