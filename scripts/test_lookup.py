"""Run with: python3 -m unittest discover scripts"""
import unittest

import lookup

SKILLS = {("green", ""): 336, ("red", ""): 262, ("yellow", "1"): 289, ("yellow", "2"): 161, ("orange", ""): 268,
          ("gray", ""): 284, ("white", ""): 284, ("foundation", ""): 270, ("stem jr", ""): 221}


def labels(request):
    return [x["label"].partition("· ")[2] for x in lookup.lookup(request)["lessons"]]


class LookupTest(unittest.TestCase):
    def test_every_lesson_in_every_workbook_is_found(self):
        for belt, versions in lookup.workbooks().items():
            for version, path in versions.items():
                book = lookup.parse_workbook(path)
                for lesson in book["lessons"]:
                    for number in range(lesson["first"], lesson["last"] + 1):
                        request = f"{belt} belt {'v' + version if version else ''} sprint {lesson['sprint']} lesson {number}"
                        with self.subTest(request):
                            found = lookup.lookup(request)["lessons"]
                            self.assertEqual([x["title"] for x in found], [lesson["title"]])
                            self.assertTrue(lesson["title"] and lesson["intro"] and lesson["objectives"])
                            self.assertTrue(all(o["name"] and o["type"] for o in lesson["objectives"]))

    def test_no_objective_is_lost(self):
        for (belt, version), total in SKILLS.items():
            book = lookup.parse_workbook(lookup.workbooks()[belt][version])
            with self.subTest(belt + version):
                self.assertEqual(sum(len(x["objectives"]) for x in book["lessons"]), total)
                self.assertEqual({x["sprint"] for x in book["lessons"]}, set(book["sprints"]))

    def test_ways_people_write_a_request(self):
        for request in ("green belt sprint 4 lessons 3 and 4", "Green Belt Sprint 4 lesson 3 and lesson 4",
                        "green belt sprint 4 hour 3 and hour 4", "GREEN S4 L3-4", "green s4 l3 l4", "green belt s4l3-4",
                        "green belt sprint 4 lessons 3–4", "green belt sprint four lessons three & four",
                        "make slides for green belt, sprint 4, lessons 3, 4 for 8 kids", "lessons 3 and 4 of green belt sprint 4",
                        "green belt sprint 4 classes 3 to 4", "green belt sprint 4 lessons 3 and 4 in 60 minutes",
                        "green belt sprint 4 lessons 3 and 4, 2 hour class", "green belt sprint 4 lessons 3 and 4 report, students: Ana, Bo"):
            with self.subTest(request):
                self.assertEqual(labels(request), ["Hour 3", "Hour 4"])
        self.assertEqual(labels("grey belt sprint 1 lesson 2"), ["Hour 2"])
        self.assertEqual(labels("STEMJr sprint 4 lesson 1"), ["Lesson 1"])
        self.assertEqual(labels("green belt sprint 4 lesson 8 and sprint 5 lesson 1"), ["Hour 8", "Hour 1"])

    def test_combined_lessons(self):
        self.assertEqual(labels("orange belt sprint 4 lessons 7 and 8"), ["Hour 7–8"])
        self.assertEqual(lookup.lookup("orange belt sprint 4 lessons 7 and 8")["notices"], [])
        self.assertIn("also covers 7", lookup.lookup("orange belt sprint 4 lesson 8")["notices"][0])

    def test_questions_instead_of_guesses(self):
        for request, code in (("yellow belt sprint 2 lesson 1", 3), ("white belt sprint 3 lesson 8", 2), ("blue belt sprint 1 lesson 1", 2),
                              ("green belt sprint 4", 2), ("green belt sprint 12 lesson 1", 2), ("green or red belt sprint 1 lesson 1", 2)):
            with self.subTest(request), self.assertRaises(lookup.LookupFailed) as caught:
                lookup.lookup(request)
            self.assertEqual(caught.exception.code, code)
        self.assertEqual(lookup.lookup("yellow belt sprint 6 lesson 1")["belt"], "Yellow Belt v1")
        self.assertEqual(lookup.lookup("yellow belt v2 sprint 2 lesson 1")["belt"], "Yellow Belt v2")


if __name__ == "__main__":
    unittest.main()
