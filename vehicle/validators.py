import re

from rest_framework.exceptions import ValidationError


class TitleValidator:

    def __init__(self, field):
        self.field = field


    def __call__(self, value):
        reg = re.compile('^[a-z0-9\.\-\ ]+$')
        temp_val = dict(value).get(self.field)
        if not bool(reg.match(temp_val)):
            raise ValidationError('Title is NOT OK')
