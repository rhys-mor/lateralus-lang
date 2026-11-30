import pytest

from lateralus_lang.query_engine import Query

def test_lambda_join_inner():
    left = [{"user_id": 1}, {"user_id": 2}]
    right = [{"order_user_id": 2}, {"order_user_id": 3}]
    predicate = lambda l, r: l["user_id"] == r["order_user_id"]

    result = Query().from_(left).join(right, predicate, kind="inner").execute()
    assert result == [{"user_id": 2, "order_user_id": 2}]

def test_lambda_join_left():
    left = [{"user_id": 1}, {"user_id": 2}]
    right = [{"order_user_id": 2}, {"order_user_id": 3}]
    predicate = lambda l, r: l["user_id"] == r["order_user_id"]

    result = Query().from_(left).join(right, predicate, kind="left").execute()
    # Expected: both left rows, second row merged, first row padded with None for right fields
    expected = [
        {"user_id": 1, "order_user_id": None},
        {"user_id": 2, "order_user_id": 2},
    ]
    assert result == expected

def test_lambda_join_right():
    left = [{"user_id": 1}, {"user_id": 2}]
    right = [{"order_user_id": 2}, {"order_user_id": 3}]
    predicate = lambda l, r: l["user_id"] == r["order_user_id"]

    result = Query().from_(left).join(right, predicate, kind="right").execute()
    # Expected: both right rows, first row merged, second row padded with None for left fields
    expected = [
        {"user_id": 2, "order_user_id": 2},
        {"user_id": None, "order_user_id": 3},
    ]
    assert result == expected