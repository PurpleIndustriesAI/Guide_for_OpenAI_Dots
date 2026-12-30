"""Astra: sterile synthetic task, clock, SQLite and provider-boundary cases."""
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import threading
import unittest
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
from dots_schedule.store import LocalSchedule, local_to_utc, event_id, provider_status, instant

NOW=local_to_utc("2030-01-01T10:00","UTC")
class Tests(unittest.TestCase):
 def setUp(self):
    self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"fixture.sqlite"
    self.s=LocalSchedule(self.path)
 def tearDown(self):
    self.s.close();self.tmp.cleanup()
 def make(self,minutes=None,title="Fictional task"):
    return self.s.create(title,"Read a fictional local note","2030-01-01T10:00","UTC",every_minutes=minutes)
 def test_once_exact_boundary_no_replay(self):
    t=self.make();self.assertEqual(self.s.poll(NOW-1),[])
    e=event_id(t,NOW);self.assertEqual(self.s.poll(NOW),[e]);self.assertEqual(self.s.poll(NOW+100),[])
    self.assertEqual(self.s.events()[0]["state"],"pending")
 def test_reopen_after_materialized(self):
    t=self.make();expected=self.s.poll(NOW);self.s.close();self.s=LocalSchedule(self.path)
    self.assertEqual(self.s.poll(NOW+1),[]);self.assertEqual([r["id"] for r in self.s.events()],expected)
 def test_fixed_utc_interval_backlog_bounded(self):
    t=self.make(1)
    self.assertEqual(self.s.poll(NOW+60*4,limit=2),[event_id(t,NOW),event_id(t,NOW+60)])
    self.assertEqual(self.s.backlog(NOW+240),1)
    self.assertEqual(len(self.s.poll(NOW+240)),3);self.assertEqual(self.s.backlog(NOW+240),0)
 def test_pause_cancels_cards_and_resume_skips_missed_occurrences(self):
    t=self.make(1);e=self.s.poll(NOW)[0];self.assertTrue(self.s.pause(t));self.assertEqual(self.s.poll(NOW+180),[])
    self.assertIsNone(self.s.begin_local_review(e,NOW+180));self.assertEqual(self.s.events()[0]["state"],"cancelled")
    self.assertTrue(self.s.resume(t,NOW+180));self.assertEqual(self.s.poll(NOW+180),[]);self.assertEqual(self.s.poll(NOW+240),[event_id(t,NOW+240)])
 def test_pause_once_expired(self):
    t=self.make();self.s.pause(t);self.s.resume(t,NOW)
    self.assertEqual(self.s.tasks()[0]["state"],"expired_paused");self.assertEqual(self.s.poll(NOW+100),[])
 def test_cancel_permanent(self):
    t=self.make(1);e=self.s.poll(NOW)[0]
    self.assertTrue(self.s.cancel(t));self.assertFalse(self.s.cancel(t));self.assertFalse(self.s.resume(t,NOW))
    self.assertEqual(self.s.poll(NOW+1000),[]);self.assertEqual(self.s.events()[0]["state"],"cancelled")
 def test_local_receipt_exact_one_use_no_external(self):
    e=event_id(self.make(),NOW)
    self.s.poll(NOW);a=self.s.begin_local_review(e,NOW);self.assertEqual(a,1)
    self.assertIsNone(self.s.begin_local_review(e,NOW));self.assertIsNone(self.s.finish_local_review(e,2,NOW))
    self.assertIsNone(self.s.finish_local_review(e,1,NOW-1))
    receipt=self.s.finish_local_review(e,1,NOW);self.assertEqual(receipt,hashlib.sha256(json.dumps(["local_review_only",e,1,NOW],separators=(",",":")).encode()).hexdigest())
    self.assertIsNone(self.s.finish_local_review(e,1,NOW));self.assertEqual(self.s.events()[0]["state"],"reviewed_local")
    self.assertFalse(provider_status()["external_delivery"])
 def test_interrupted_review_explicit_recovery(self):
    e=event_id(self.make(),NOW);self.s.poll(NOW);a=self.s.begin_local_review(e,NOW)
    self.s.close();self.s=LocalSchedule(self.path)
    self.assertEqual(self.s.events()[0]["state"],"reviewing")
    self.assertIsNone(self.s.begin_local_review(e,NOW+5))
    self.assertFalse(self.s.recover_uncertain(e,2));self.assertTrue(self.s.recover_uncertain(e,a))
    self.assertFalse(self.s.recover_uncertain(e,a));self.assertIsNone(self.s.finish_local_review(e,a,NOW+6))
    self.assertEqual(self.s.events()[0]["state"],"uncertain")
 def test_pause_in_flight_holds(self):
    t=self.make();e=self.s.poll(NOW)[0];a=self.s.begin_local_review(e,NOW)
    self.s.pause(t);self.assertEqual(self.s.events()[0]["state"],"uncertain");self.assertIsNone(self.s.finish_local_review(e,a,NOW))
 def test_concurrent_poll_and_claim_single_winner(self):
    self.make();b=threading.Barrier(2)
    def poll(_):
      s=LocalSchedule(self.path);b.wait();r=s.poll(NOW);s.close();return r
    with ThreadPoolExecutor(2) as pool:r=list(pool.map(poll,range(2)))
    self.assertEqual(sorted(map(len,r)),[0,1]);e=self.s.events()[0]["id"];b=threading.Barrier(2)
    def claim(_):
      s=LocalSchedule(self.path);b.wait();v=s.begin_local_review(e,NOW);s.close();return v
    with ThreadPoolExecutor(2) as pool:r=list(pool.map(claim,range(2)))
    self.assertEqual(sorted(map(str,r)),["1","None"])
 def test_timezone_and_dst_explicit(self):
    a=local_to_utc("2030-11-03T01:30","America/Los_Angeles",0)
    b=local_to_utc("2030-11-03T01:30","America/Los_Angeles",1);self.assertEqual(b-a,3600)
    for local,zone,fold in [("2030-11-03T01:30","America/Los_Angeles",None),("2030-03-10T02:30","America/Los_Angeles",None),("2030-01-01T10:00","UTC",1),("2030-01-01T10:00","Invalid/Zone",None)]:
      with self.assertRaises(ValueError):local_to_utc(local,zone,fold)
 def test_extreme_timezone_conversion_typed_and_valid_utc_bounds(self):
    for local,zone in [("9999-12-31T23:59:59","America/Los_Angeles"),("0001-01-01T00:00:00","Asia/Tokyo")]:
      with self.subTest(local=local,zone=zone),self.assertRaises(ValueError):local_to_utc(local,zone)
    with patch("dots_schedule.store.ZoneInfo",side_effect=OSError("fictional timezone source unavailable")),self.assertRaises(ValueError):local_to_utc("2030-01-01T10:00","UTC")
    self.assertEqual(local_to_utc("1970-01-01T00:00:00","UTC"),0)
    self.assertEqual(local_to_utc("9999-12-31T23:59:59","UTC"),253402300799)
    self.assertEqual(instant(0),"1970-01-01T00:00:00Z")
    self.assertEqual(instant(253402300799),"9999-12-31T23:59:59Z")
    t=self.s.create("Upper UTC boundary","Fictional","9999-12-31T23:59:59","UTC")
    self.assertIn("DTSTART:99991231T235959Z",self.s.provider_plan(t,NOW)["schedule_proposal"])
 def test_bad_scalars_rejected(self):
    for interval in [True,0,-1,1.5,999999]:
      with self.assertRaises(ValueError):self.make(interval)
    for now in [True,-1,1.2]:
      with self.assertRaises(ValueError):self.s.poll(now)
 def test_provider_draft_manual_only_and_metadata_private(self):
    t=self.make(15);plan=self.s.provider_plan(t,NOW-1);self.assertEqual(plan["state"],"local_draft_only")
    self.assertEqual(plan["schedule_proposal"],"BEGIN:VEVENT\r\nDTSTART:20300101T100000Z\r\nRRULE:FREQ=MINUTELY;INTERVAL=15\r\nEND:VEVENT\r\n")
    with self.assertRaises(ValueError):self.s.provider_plan(t,NOW)
    self.assertNotIn("prompt",self.s.tasks()[0]);self.assertFalse(plan["external_delivery"]);self.assertFalse(provider_status()["connected"])
    self.s.pause(t)
    with self.assertRaises(ValueError):self.s.provider_plan(t,NOW-1)
 def test_transaction_failure_no_partial_advance(self):
    t=self.make(1);self.s.db.execute("CREATE TRIGGER reject_event BEFORE INSERT ON events BEGIN SELECT RAISE(ABORT,'synthetic'); END")
    with self.assertRaises(sqlite3.IntegrityError):self.s.poll(NOW)
    self.assertEqual(self.s.tasks()[0]["next_due"],NOW);self.assertEqual(self.s.events(),[])
 def test_existing_unrelated_db_preserved(self):
    other=self.path.with_name("other.sqlite");db=sqlite3.connect(other);db.execute("CREATE TABLE fiction(x)");db.commit();db.close()
    other.chmod(0o600);before=other.read_bytes()
    with self.assertRaises(ValueError):LocalSchedule(other)
    self.assertEqual(other.read_bytes(),before)
 def test_private_database_existing_alias_rejected(self):
    alias=self.path.with_name("alias.sqlite")
    try:alias.hardlink_to(self.path)
    except OSError:self.skipTest("hardlink unavailable")
    with self.assertRaises(ValueError):LocalSchedule(alias)
if __name__=="__main__":unittest.main()
