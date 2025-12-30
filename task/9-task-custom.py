from task.app.main import run

run(
    deployment_name='claude-sonnet-4-5@20250929',
    print_request=True,
    print_only_content=False,
    custom_fields={"configuration": {"enable_citations": True}},
)