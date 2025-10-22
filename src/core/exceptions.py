"""кастомные исключения"""

class BadRequestError(Exception):
    """Некорректный запрос (400)"""
    pass

class NotFoundError(Exception):
    """Ресурс не найден (404)"""
    pass


class UnauthorizedError(Exception):
    """Не авторизован (401)"""
    pass


class ForbiddenError(Exception):
    """Нет доступа (403)"""
    pass
