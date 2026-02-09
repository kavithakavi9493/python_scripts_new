import json

with open("spring.json", "r") as f:
    data = json.load(f)

spring_core = data["org.springframework:spring-core"]

for version, info in spring_core.items():
    print(f"Version: {version}")
    print(f"  Package Name: {info['UniquePackageName']}")
    print(f"  Language: {info['ProgrammingLanguage']}")
    print(f"  License: {info['License']}")
    print(f"  Build Cmd: {info['BuildCmd']}")
    print(f"  Dependencies: {info['Dependencies']}")
    print()
