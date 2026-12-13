import unittest

from tools.pattern_advisor import rank_patterns


class PatternAdvisorTests(unittest.TestCase):
    def test_strategy_for_interchangeable_algorithms(self):
        result = rank_patterns("Tenho diferentes algoritmos de cálculo e preciso variar comportamento")
        self.assertEqual(result["status"], "candidate_patterns")
        self.assertEqual(result["recommendations"][0]["pattern"], "Strategy")

    def test_facade_for_multiple_subsystems(self):
        result = rank_patterns("Preciso simplificar chamada de vários serviços e subsistemas")
        names = [item["pattern"] for item in result["recommendations"]]
        self.assertIn("Facade", names)

    def test_inconclusive_for_unknown_scenario(self):
        result = rank_patterns("Preciso melhorar meu sistema")
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result["recommendations"], [])

    def test_empty_problem_rejected(self):
        with self.assertRaises(ValueError):
            rank_patterns("   ")

    def test_singleton_tradeoff_is_explicit(self):
        result = rank_patterns("O sistema precisa de uma única instância compartilhada")
        self.assertEqual(result["recommendations"][0]["pattern"], "Singleton")
        self.assertIn("estado global", result["recommendations"][0]["tradeoff"])


if __name__ == "__main__":
    unittest.main()
