class ext_l4l:
    __l4l_info = {}

    def get_l4l_info(self):
        return ext_l4l.__l4l_info

    def set_l4l_info(self, info):
        # Station, Fav, Bitrate, Genres, logo, rec and akt_txt are stored as provided.
        ext_l4l.__l4l_info = info
