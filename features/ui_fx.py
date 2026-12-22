"""担当6の拡張機能。"""

from typing import TYPE_CHECKING

import pygame as pg

from features import tetris_assist

if TYPE_CHECKING:
    from core.board_base import BoardBase


def on_draw(screen: pg.Surface, board: "BoardBase") -> None:
    """基本描画後の画面と操作中の盤面を受け取る。"""
    # TODO: タイトル、選択、ポーズ、リザルト、BGM・SE、消去演出
    tetris_assist.on_draw(screen, board)
