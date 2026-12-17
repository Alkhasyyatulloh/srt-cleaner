import unittest
from srt_cleaner import parse_srt, clean_cues, render_srt
SAMPLE="1\n00:00:01,000 --> 00:00:02,000\nHello\n\n2\n00:00:02,000 --> 00:00:03,000\nHello\n\n3\n00:00:04,000 --> 00:00:05,000\n\n"
class TestSrtCleaner(unittest.TestCase):
    def test_merges_adjacent_duplicates(self):
        cues=clean_cues(parse_srt(SAMPLE))
        self.assertEqual(len(cues),1)
        self.assertEqual(cues[0][1],"00:00:03,000")
    def test_render_renumbers(self):
        self.assertTrue(render_srt([("00:00:01,000","00:00:02,000","Hi")]).startswith("1\n"))
if __name__=="__main__": unittest.main()
