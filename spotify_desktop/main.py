import time
from typing import Optional

import pandas as pd
import pyautogui as gui


class Automation:
    def __init__(self, file: str):
        self.df = pd.read_csv(file, sep=",")


    def run(self):
        for _, row in self.df.iterrows():
            self.open_spotify()
            self.create_playlist(row["playlist_name"])
            self.search(row['search'])
            self.playlist()

    def open_spotify(self):
        spotify_icon = (1070, 1058)
        time.sleep(2)
        gui.moveTo(spotify_icon[0], spotify_icon[1])
        gui.click(spotify_icon[0], spotify_icon[1], interval=1.0)
        gui.press("esc", presses=3)

    def search(self, word: str):
        search_bar_xy = (883, 35)
        time.sleep(2)
        gui.moveTo(search_bar_xy[0], search_bar_xy[1])
        gui.click(search_bar_xy[0], search_bar_xy[1], interval=1.0)
        gui.hotkey("ctrl", "a")
        gui.press("backspace")
        gui.write(word)
        gui.press("enter")

    def playlist(self):
        options = (1434, 234)
        time.sleep(2)
        gui.moveTo(options[0], options[1])
        gui.click(options[0], options[1], interval=3.0)

        adic_playlist = (1548, 279)
        gui.moveTo(adic_playlist[0], adic_playlist[1])

        add_playlist = (1282, 359)
        gui.click(add_playlist[0], add_playlist[1], interval=3.0)

    def create_playlist(self, playlist_name: Optional[str]):
        if playlist_name:
            new_playlist_xy = (45, 144)
            gui.click(new_playlist_xy[0], new_playlist_xy[1], interval=3.0)

            new_playlist_icon = (60, 202)
            gui.click(new_playlist_icon[0], new_playlist_icon[1], interval=3.0)

            playlist_rename_xy = (540, 264)
            gui.click(playlist_rename_xy[0], playlist_rename_xy[1], interval=3.0)

            gui.write(playlist_name)

            save_btn = (1135, 620)
            gui.click(save_btn[0], save_btn[1], interval=3.0)

Automation("file.csv").run()
# capture_position()
