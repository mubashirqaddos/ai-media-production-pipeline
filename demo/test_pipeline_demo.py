import unittest
from pipeline_demo import pipeline_status
class PipelineDemoTest(unittest.TestCase):
    def test_next_stage(self):
        self.assertEqual(pipeline_status({"completed":["script"]})["next_stage"],"voice")
    def test_failure_holds_for_review(self):
        self.assertEqual(pipeline_status({"failed_stage":"render"})["status"],"needs_review")
    def test_complete(self):
        done=["script","voice","render","thumbnail","upload","review"]
        self.assertEqual(pipeline_status({"completed":done})["status"],"complete")
if __name__=="__main__": unittest.main()
