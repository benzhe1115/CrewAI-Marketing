from flows import MarketingFlow


def main():
    input_data = {
        "customer_domain": "https://www.emqx.com",
        "project_description": (
            "EMQX 是面向物联网、车联网和工业互联网场景的云原生 MQTT 消息中间件，"
            "帮助企业实现海量设备连接、实时消息传输和数据集成。"
        ),
    }
    result = MarketingFlow().kickoff(input_data)
    print(result)


if __name__ == "__main__":
    main()
