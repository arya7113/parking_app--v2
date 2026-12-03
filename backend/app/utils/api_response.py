class ApiResponse:
    STATUS_SUCCESS = 200
    STATUS_BAD_REQUEST = 400
    STATUS_UNAUTHORIZED = 401
    STATUS_FORBIDDEN = 403
    STATUS_NOT_FOUND = 404
    STATUS_CONFLICT = 409
    STATUS_SERVER_ERROR = 500
    STATUS_INTERNAL_ERROR = 500

    def __init__(self, success=True, message='', data=None, status_code=200):
        self.success = success
        self.message = message
        self.data = data or {}
        self.status_code = status_code

    def to_dict(self):
        return {
            'success': self.success,
            'message': self.message,
            'data': self.data
        }

    @classmethod
    def success(cls, data=None, message='Success'):
        return cls(success=True, data=data, message=message, status_code=cls.STATUS_SUCCESS)

    @classmethod
    def error(cls, message='Error', status_code=500):
        return cls(success=False, message=message, status_code=status_code)

    @classmethod
    def unauthorized(cls, message='Unauthorized'):
        return cls(success=False, message=message, status_code=cls.STATUS_UNAUTHORIZED)
