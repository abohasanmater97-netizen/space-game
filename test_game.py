"""Run with python -m unittest. No display, controllers or personal scores needed."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy", SDL_RENDER_DRIVER="software")

import storage
import main as m
import pygame as pg


class GameTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.enterContext(patch.object(storage, "DATA", Path(directory.name)))
        self.enterContext(patch.object(m, "PADS", [None] * 4))
        self.g = m.Game()

    def press(self, key):
        self.assertTrue(self.g.handle(pg.event.Event(pg.KEYDOWN, key=key)))

    def test_keyboard_start_pause_resume(self):
        for rush in (False, True):
            for players in range(1, 5):
                with self.subTest(rush=rush, players=players):
                    self.g = g = m.Game()
                    if rush:
                        self.press(pg.K_TAB)
                    self.press(getattr(pg, "K_" + str(players)))
                    g.draw()
                    self.press(pg.K_RETURN)
                    self.assertEqual(g.state, "select")
                    for player in g.act:
                        self.press(player.ctrl["fire"][0])
                    g.draw()
                    self.press(pg.K_RETURN)
                    self.assertEqual((g.state, len(g.act), g.rush), ("playing", players, rush))
                    for _ in range(180):
                        g.update(1 / 60)
                    self.assertEqual(g.phase, "fight")
                    g.draw()
                    self.press(pg.K_p)
                    before = g.mtime
                    g.update(1)
                    self.assertEqual(g.mtime, before)
                    self.press(pg.K_ESCAPE)
                    self.assertEqual(g.state, "playing")

    def test_routes_and_shops(self):
        for rush, total, shops in [(False, 12, [3, 6, 9, 11]), (True, 3, [1, 2])]:
            g = m.Game()
            g.rush = rush
            g.start()
            seen = []
            for i in range(total):
                self.assertEqual(g.mi, i)
                g.timer = 0
                g.update(.01)
                if g.mission["type"] == "boss":
                    g.boss_die()
                    g.boss.death_t = 2.4
                else:
                    self.assertFalse(rush)
                    g.progress = g.mtime = g.mission["target"]
                g.update(.01)
                self.assertEqual(g.phase, "clear")
                g.timer = 0
                g.update(.01)
                if g.state == "shop":
                    seen.append(i + 1)
                    g.draw()
                    g.cursor[0] = 6
                    g.shop_buy(0)
                    g.update(.01)
            self.assertEqual(g.state, "win")
            self.assertEqual(seen, shops)
            g.draw()

    def test_separate_records_and_restart(self):
        g = self.g
        for rush, score in [(False, 800), (True, 100), (False, 600)]:
            g.rush = rush
            g.start()
            g.act[0].gain(score)
            g.end_game("game_over")
        self.assertEqual(storage.load_scores(), {"1": 800, "rush-1": 100})
        g.start()
        self.assertEqual((g.shake, g.best_chain, g.team_score()), (0, 0, 0))

    def test_team_combo_breaks_on_hit_and_timeout(self):
        g = self.g
        g.nplayers = 2
        g.start()
        for i in range(15):
            g.kill_enemy(m.Enemy("grunt", 400, 150), g.act[i % 2])
        self.assertEqual(g.team_score(), 10 * (4 + 10 + 15 + 4))
        g.hurt_player(g.act[0])
        self.assertEqual(g.chain, 0)
        g.kill_enemy(m.Enemy("grunt", 400, 150), g.act[0])
        for _ in range(52):
            g.update(.05)
        self.assertEqual((g.chain, g.best_chain), (0, 15))

    def test_warp_expires_and_only_slows_hostiles(self):
        g = self.g
        g.start()
        g.collect(m.Pickup(0, 0, "T"), g.act[0])
        grunt = m.Enemy("grunt", 100, 100)
        g.enemies.append(grunt)
        shot = m.PBullet(800, 450, 0)
        g.bullets.append(shot)
        g.update(.05)
        self.assertAlmostEqual(grunt.y, 100 + grunt.spd * .05 * .45)
        self.assertAlmostEqual(shot.y, 450 + shot.vy * .05)
        for _ in range(121):
            g.update(.05)
        self.assertEqual(g.warp, 0)

    def test_sentinel_ring(self):
        enemy = m.Enemy("sentinel", 500, 200)
        enemy.shot = 0
        enemy.update(.01, self.g)
        self.assertEqual(len(self.g.ebullets), 8)

    def test_piercing_shot_hits_missile_once(self):
        g = self.g
        g.start()
        shot = m.PBullet(500, 450, 0, pierce=3, speed=0)
        missile = m.Missile(500, 450, 0, speed=0)
        g.missiles.append(missile)
        g.bullets.append(shot)
        for _ in range(3):
            g.update(.01)
        self.assertEqual((missile.hp, shot.pierce), (1, 2))

    def test_settings_and_damaged_saves(self):
        storage.save_settings(False, 3, True)
        self.assertEqual(storage.load_settings(), {"music": False, "volume": 3, "reduced_fx": True})
        (storage.DATA / "settings.json").write_text('{"volume": -1}')
        (storage.DATA / "highscores.json").write_text("{")
        self.assertEqual(storage.load_settings()["volume"], 2)
        self.assertEqual(storage.load_scores(), {})

    def test_mouse_and_guide(self):
        g = self.g
        for rect in (m.MODE_RECT, m.PLAYERS_RECT, m.HELP_RECT):
            g.handle(pg.event.Event(pg.MOUSEBUTTONDOWN, button=1, pos=rect.center))
        self.assertEqual((g.rush, g.nplayers, g.state), (True, 2, "guide"))
        g.draw()
        self.press(pg.K_ESCAPE)
        self.assertEqual(g.state, "menu")

    def test_shop_preserves_score(self):
        g = self.g
        g.start()
        g.open_shop()
        p = g.act[0]
        p.gain(700)
        g.cursor[0] = 3
        g.shop_buy(0)
        self.assertEqual((p.fire_lv, p.credits, p.score), (1, 0, 700))


if __name__ == "__main__":
    unittest.main()
