import json

import requests


def main():
    payload = {
        "stream": False,
        "messages": [
            {
                "role": "user",
                "customer_domain": "https://www.emqx.com",
                "project_description": (
                    "EMQX 是面向物联网、车联网和工业互联网场景的云原生 MQTT 消息中间件，"
                    "需要生成市场分析、营销策略、活动创意和营销文案。"
                ),
            }
        ],
    }
    response = requests.post(
        "http://localhost:8012/v1/chat/completions",
        json=payload,
        timeout=900,
    )
    response.raise_for_status()
    print(json.dumps(response.json(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
