from app.engine.action_executor import executor

print(
    executor.execute(
        {
            "category": "telegram",
            "action": "telegram_open"
        }
    )
)

print(
    executor.execute(
        {
            "category": "system",
            "action": "volume_up"
        }
    )
)

print(
    executor.execute(
        {
            "category": "vision",
            "action": "describe_scene"
        }
    )
)