"""
Python 3.14 compatibility patch for Django template context copying.

Python 3.14 changed super() copy behaviour, which breaks older Django
BaseContext.__copy__() used by admin list views and template rendering.
"""
import copy
import sys


def apply_django_py314_patches():
    if sys.version_info < (3, 14):
        return

    from django.template.context import BaseContext, Context

    if getattr(BaseContext.__copy__, '_py314_patched', False):
        return

    def basecontext_copy(self):
        duplicate = object.__new__(self.__class__)
        duplicate.__dict__ = copy.copy(self.__dict__)
        duplicate.dicts = self.dicts[:]
        return duplicate

    basecontext_copy._py314_patched = True
    BaseContext.__copy__ = basecontext_copy

    def context_copy(self):
        duplicate = basecontext_copy(self)
        duplicate.render_context = copy.copy(self.render_context)
        return duplicate

    Context.__copy__ = context_copy
