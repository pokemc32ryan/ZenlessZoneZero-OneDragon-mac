import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from one_dragon.base.controller.pc_game_window import PcGameWindow


def is_mac() -> bool:
    """当前是否为 macOS 平台"""
    return sys.platform == 'darwin'


def create_game_window(
    standard_width: int = 1920,
    standard_height: int = 1080,
) -> 'PcGameWindow':
    """按平台创建游戏窗口实例"""
    if is_mac():
        from one_dragon.base.controller.mac.mac_game_window import MacGameWindow

        return MacGameWindow(
            standard_width=standard_width,
            standard_height=standard_height,
        )
    from one_dragon.base.controller.pc_game_window import PcGameWindow

    return PcGameWindow(
        standard_width=standard_width,
        standard_height=standard_height,
    )
