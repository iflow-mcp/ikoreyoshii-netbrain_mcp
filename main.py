"""
NetBrain MCP 主模块
"""

import logging
import sys
import os

# 设置环境变量禁用Web服务器
os.environ["DISABLE_WEB_SERVER"] = "1"

from server import mcp

def main():
    """主函数，启动NetBrain MCP服务器"""
    # 设置日志到stderr，避免干扰MCP协议通信
    logging.basicConfig(
        level=logging.WARNING,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(stream=sys.stderr)
        ]
    )
    logger = logging.getLogger("netbrain_mcp")

    # 启动MCP服务器（不输出启动信息）
    try:
        mcp.run()
    except KeyboardInterrupt:
        logger.info("收到中断信号，关闭服务器...")
    except Exception as e:
        logger.error(f"服务器运行时出错: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()