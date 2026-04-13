# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_options.py::TestFieldOrdering::test_declared_field_order_is_maintained_on_dump tests/test_options.py::TestFieldOrdering::test_declared_field_order_is_maintained_on_load tests/test_options.py::TestFieldOrdering::test_nested_field_order_with_only_arg_is_maintained_on_dump tests/test_options.py::TestFieldOrdering::test_nested_field_order_with_only_arg_is_maintained_on_load tests/test_options.py::TestIncludeOption::test_included_fields_ordered_after_declared_fields -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
