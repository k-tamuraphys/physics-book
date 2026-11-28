#!/usr/bin/env python3
"""ビルドシステムの動作確認用の図（fig-99-sample）。

本文の図と同じ手順（figures/src/bookstyle.py）で figures/fig-99-sample.{svg,pdf,png} を作る。
build/build.sh sample が、図がまだ無いときに自動で実行する。手で実行するなら

    PYTHONPATH=/workspace/tools/pylib python3 build/sample/fig_99_sample.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "figures", "src")))

import numpy as np  # noqa: E402

import bookstyle as bs  # noqa: E402

theta = np.linspace(0.0, 2.0 * np.pi, 400)
fig, ax = bs.figure(width=6.0, height=3.4)
ax.plot(theta, np.cos(theta / 2) ** 2, color=bs.C["blue"], label=r"$\cos^2(\theta/2)$（結果 $+1$）")
ax.plot(theta, np.sin(theta / 2) ** 2, color=bs.C["orange"], label=r"$\sin^2(\theta/2)$（結果 $-1$）")
ax.set_xlabel(r"測定方向の角度 $\theta$")
ax.set_ylabel("確率")
ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-0.03, 1.03)
ax.legend(loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.16))
bs.save(fig, "fig-99-sample")
