import unittest
from eks_health import evaluate, DEMO
class T(unittest.TestCase):
    def test_healthy(self): self.assertEqual(evaluate(*DEMO),[])
    def test_crashloop_detected(self):
        pods=[{"metadata":{"name":"x","namespace":"prod"},"status":{"phase":"Running","containerStatuses":[{"restartCount":9}]}}]
        self.assertTrue(any("restarts=9" in i for i in evaluate(DEMO[0],pods,DEMO[2])))
    def test_deployment_short(self):
        d=[{"metadata":{"name":"api","namespace":"prod"},"spec":{"replicas":3},"status":{"availableReplicas":1}}]
        self.assertTrue(evaluate(DEMO[0],DEMO[1],d))
if __name__=="__main__": unittest.main()
