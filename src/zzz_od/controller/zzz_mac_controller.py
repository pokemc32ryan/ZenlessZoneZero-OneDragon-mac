from zzz_od.controller.zzz_pc_controller import ZPcController


class ZMacController(ZPcController):
    """macOS 平台绝区零控制器"""

    def move_mouse_relative(self, dx: float, dy: float) -> None:
        """
        相对移动鼠标（通过 macOS 虚拟 HID 设备）

        Args:
            dx: 横向移动距离，正数向右
            dy: 纵向移动距离，正数向下
        """
        if dx == 0 and dy == 0:
            return
        if not self.game_win.is_win_active:
            self.game_win.active()
        self._get_mac_virtual_hid_mouse().move_relative(round(dx), round(dy))
