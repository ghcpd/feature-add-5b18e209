"""Tests for field ordering behavior in marshmallow schemas.

These tests verify that Schema serialization and deserialization
preserve the declared field order, which is a documented guarantee.
"""
from marshmallow import EXCLUDE, Schema, fields


class SimpleSchema(Schema):
    alpha = fields.String()
    beta = fields.String()
    gamma = fields.String()
    delta = fields.String()


class NestedChild(Schema):
    x = fields.String()
    y = fields.String()
    z = fields.String()


class NestedParent(Schema):
    child = fields.Nested(NestedChild)
    name = fields.String()


class IncludeSchema(Schema):
    name = fields.String()
    email = fields.String()

    class Meta:
        include = {
            "from": fields.Str(),
            "to": fields.Str(),
        }


def test_dump_preserves_declared_field_order():
    """Fields should appear in the serialized output in the order they
    were declared on the schema class."""
    schema = SimpleSchema()
    data = schema.dump({"alpha": "a", "beta": "b", "gamma": "g", "delta": "d"})
    keys = list(data.keys())
    assert keys == ["alpha", "beta", "gamma", "delta"]


def test_load_preserves_declared_field_order():
    """Deserialized output should maintain declared field order."""
    schema = SimpleSchema()
    data = schema.load(
        {"delta": "d", "gamma": "g", "beta": "b", "alpha": "a"}
    )
    keys = list(data.keys())
    assert keys == ["alpha", "beta", "gamma", "delta"]


def test_nested_field_order_preserved_on_dump():
    """Nested schema fields should also preserve declaration order."""
    schema = NestedParent()
    obj = {"child": {"z": "3", "y": "2", "x": "1"}, "name": "test"}
    data = schema.dump(obj)
    assert list(data["child"].keys()) == ["x", "y", "z"]


def test_included_fields_appear_after_declared():
    """Fields from Meta.include should come after declared fields."""
    schema = IncludeSchema()
    data = schema.load(
        {"name": "Jo", "email": "jo@x.com", "from": "US", "to": "UK"}
    )
    keys = list(data.keys())
    assert keys == ["name", "email", "from", "to"]


def test_only_preserves_specified_order():
    """Using only=(...) should produce output in the order specified."""
    schema = SimpleSchema(only=("alpha", "gamma"))
    data = schema.dump({"alpha": "a", "gamma": "g"})
    keys = list(data.keys())
    assert keys == ["alpha", "gamma"]


def test_field_order_roundtrip():
    """Dump followed by load should preserve field ordering through
    the full serialization/deserialization cycle."""
    schema = SimpleSchema()
    dumped = schema.dump({"alpha": "a", "beta": "b", "gamma": "g", "delta": "d"})
    loaded = schema.load(dumped)
    assert list(dumped.keys()) == list(loaded.keys())
