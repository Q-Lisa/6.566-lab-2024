## This module wraps SQLalchemy's methods to be friendly to
## symbolic / concolic execution.

import sqlalchemy.orm
from . import fuzzy

oldget = sqlalchemy.orm.query.Query.get
def newget(query, primary_key):
  ## Exercise 8: your code here.
  ##
  ## Find the object with the primary key "primary_key" in SQLalchemy
  ## query object "query", and do so in a symbolic-friendly way.
  ##
  ## Hint: given a SQLalchemy row object r, you can find the name of
  ## its primary key using r.__table__.primary_key.columns.keys()[0]
  for obj in query:
    pk_name = obj.__table__.primary_key.columns.keys()[0]
    pk_value = getattr(obj, pk_name)
    eq = fuzzy.sym_eq(fuzzy.ast(primary_key), fuzzy.ast(pk_value))
    if fuzzy.concolic_bool(eq, pk_value == primary_key):
      return obj

  return None

sqlalchemy.orm.query.Query.get = newget
