from workflow import workflow


result = workflow.invoke(
    {"question": "Who won the 2024 WNBA Championship?"}
)
print(result)
