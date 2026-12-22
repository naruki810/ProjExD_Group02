"""担当3の拡張機能。"""

from typing import TYPE_CHECKING

import pygame as pg

import settings as cfg

if TYPE_CHECKING:
    from core.tetris_board import TetrisBoard


def on_spawn(board: "TetrisBoard") -> None:
    """生成直後のテトリミノを受け取る。"""
    # TODO: Hold、Next 複数予告、ゴースト、7-Bag、SRS キック
    pass

def _can_place(board: "TetrisBoard", x: int, y: int) -> bool:
    """指定した基準座標 (x, y) に現在のミノを置けるか判定する。"""
    for ox, oy, _ in board.piece:
        gx = x + ox
        gy = y + oy
        if gx < 0 or gx >= board.cols or gy >= board.rows:
            return False
        if gy >= 0 and board.grid[gy][gx] != 0:
            return False
    return True


def draw_ghost(screen: pg.Surface, board: "TetrisBoard") -> None:
    """テトリス盤面に現在のミノの落下予測位置（ゴースト）を半透明で描く。"""
    if board.over or not board.piece:
        return

    # 1. 今の位置から、ぶつかる直前まで y を下げる
    ghost_y = board.y
    while _can_place(board, board.x, ghost_y + 1):
        ghost_y += 1

    # すでに一番下にいるときは描かない
    if ghost_y == board.y:
        return

    # 2. settings.py の TETRIS_GRID から1マスのサイズ(27)を取得して、半透明の枠を作る
    cell = cfg.TETRIS_GRID[3]
    ghost_surf = pg.Surface((cell, cell), pg.SRCALPHA)
    pg.draw.rect(ghost_surf, (255, 255, 255, 160), (0, 0, cell, cell), width=2)

    # 3. ゴーストを盤面に描画する
    for ox, oy, _ in board.piece:
        gx = board.x + ox
        gy = ghost_y + oy
        if gy < 0:
            continue
        px = board.rect.x + gx * cell
        py = board.rect.y + gy * cell
        screen.blit(ghost_surf, (px, py))


def on_draw(screen: pg.Surface, board) -> None:
    """main.py から毎フレーム呼ばれる演出用フック。"""
    from core.tetris_board import TetrisBoard

    if isinstance(board, TetrisBoard):
        draw_ghost(screen, board)