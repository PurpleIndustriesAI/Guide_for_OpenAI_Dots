"""Astra fictional local simulation regression controls."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from dots_schedule.store import LocalSchedule, local_to_utc
from dots_schedule.reminder import simulate_reminder, simulate_task, canonical
NOW=local_to_utc("2030-01-01T10:00","UTC")
class Simulation(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/"fixture.sqlite";self.s=LocalSchedule(self.path)
        self.addCleanup(lambda:self.s.close())
    def task(self):
        return self.s.create("Example","Fictional check status","2030-01-01T10:00","UTC",every_minutes=15)
    def event(self):
        task=self.task();return task,self.s.poll(NOW)[0]
    def test_exact_receipt_restart_no_replay(self):
        t,e=self.event();first=simulate_reminder(self.s,e,NOW);self.assertEqual(first["state"],"simulated")
        receipt=first["receipt"];payload={k:v for k,v in receipt.items() if k!="receipt_sha256"}
        self.assertEqual(hashlib.sha256(canonical(payload)).hexdigest(),receipt["receipt_sha256"])
        self.assertFalse(receipt["external_delivery"]);self.assertEqual(receipt["task_id"],t)
        self.assertEqual(receipt["message_sha256"],hashlib.sha256(b"Fictional check status").hexdigest())
        self.s.close();self.s=LocalSchedule(self.path)
        again=simulate_reminder(self.s,e,NOW+10)
        self.assertEqual(again,{"state":"already_simulated","receipt":receipt,"external_delivery":False})
        self.assertEqual(self.s.events()[0]["attempt"],1)
    def test_pause_resume_cancel_and_target_selection(self):
        t=self.task();other=self.task();self.s.poll(NOW)
        self.s.pause(t);self.assertEqual(simulate_task(self.s,t,NOW)["results"],[])
        self.assertTrue(self.s.resume(t,NOW+1));self.s.poll(NOW+900)
        self.assertEqual(len(simulate_task(self.s,t,NOW+900)["results"]),1)
        self.assertTrue(all(r["state"]=="pending" for r in self.s.events() if r["task_id"]==other))
        self.s.cancel(t);self.s.poll(NOW+1800)
        self.assertEqual(simulate_task(self.s,t,NOW+1800)["results"],[])
    def test_existing_review_and_uncertain_cannot_claim_simulation(self):
        _,e=self.event();n=self.s.begin_local_review(e,NOW)
        self.assertEqual(simulate_reminder(self.s,e,NOW)["state"],"held")
        self.s.finish_local_review(e,n,NOW)
        self.assertEqual(simulate_reminder(self.s,e,NOW)["state"],"held")
        self.s.poll(NOW+900);new=self.s.events()[-1]["id"];n=self.s.begin_local_review(new,NOW+900)
        self.s.recover_uncertain(new,n)
        self.assertEqual(simulate_reminder(self.s,new,NOW+900)["state"],"held")
    def test_unknown_and_future_held(self):
        _,e=self.event()
        self.assertEqual(simulate_reminder(self.s,"f"*64,NOW)["state"],"held")
        self.assertEqual(simulate_reminder(self.s,e,NOW-1)["state"],"held")
        self.assertEqual(self.s.events()[0]["state"],"pending")
    def test_failed_update_rolls_back(self):
        _,e=self.event()
        self.s.db.execute("CREATE TRIGGER skip_sim BEFORE UPDATE ON events BEGIN SELECT RAISE(IGNORE); END")
        with self.assertRaises(ValueError):simulate_reminder(self.s,e,NOW)
        self.assertEqual(self.s.events()[0]["state"],"pending")
        self.s.db.execute("DROP TRIGGER skip_sim")
        self.assertEqual(simulate_reminder(self.s,e,NOW)["state"],"simulated")
    def test_two_connections_only_one_simulation(self):
        _,e=self.event()
        def work(_):
            s=LocalSchedule(self.path)
            try:return simulate_reminder(s,e,NOW)
            finally:s.close()
        with ThreadPoolExecutor(max_workers=2) as pool:out=list(pool.map(work,range(2)))
        self.assertEqual({x["state"] for x in out},{"simulated","already_simulated"})
        self.assertEqual(out[0]["receipt"],out[1]["receipt"])
    def test_receipt_drift_held_without_replay(self):
        t,e=self.event();simulate_reminder(self.s,e,NOW)
        self.s.db.execute("UPDATE tasks SET prompt='Fictional changed' WHERE id=?",(t,))
        self.assertEqual(simulate_reminder(self.s,e,NOW)["state"],"held")
        self.assertEqual(self.s.events()[0]["attempt"],1)
    def test_invalid_identity_and_bounds(self):
        for value in (True,"bad",None):
            with self.assertRaises(ValueError):simulate_reminder(self.s,value,NOW)
        t=self.task()
        with self.assertRaises(ValueError):simulate_task(self.s,t,NOW,True)
    def test_pause_after_receipt_readback_is_not_new_effect(self):
        t,e=self.event();first=simulate_reminder(self.s,e,NOW)
        self.s.pause(t);again=simulate_reminder(self.s,e,NOW+1)
        self.assertEqual(again["state"],"already_simulated");self.assertEqual(first["receipt"],again["receipt"])
if __name__=="__main__":unittest.main()
