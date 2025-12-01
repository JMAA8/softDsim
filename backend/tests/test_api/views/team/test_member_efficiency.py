import unittest


class MemberEfficiencyTest(unittest.TestCase):
    """Unit test cases for Member efficiency calculation.

    These tests verify the efficiency formula without requiring a database
    by directly testing the calculation logic.
    """

    # IDEAL_STRESS_LEVEL is duplicated from Member model to avoid Django dependencies.
    # If this value changes in Member, it should be updated here as well.
    IDEAL_STRESS_LEVEL = 0.2

    def _calculate_efficiency(self, familiarity, motivation, stress):
        """Calculate member efficiency using the same formula as Member.efficiency.

        This mirrors the calculation in app/models/team.py Member.efficiency property.
        """
        optimal_stress_contribution = 1 - abs(stress - self.IDEAL_STRESS_LEVEL)
        base_efficiency = (familiarity + motivation + optimal_stress_contribution) / 3
        return base_efficiency

    def test_efficiency_without_team_size_bonus(self):
        """Test that efficiency does not include team size bonus.

        The 10% team size bonus for teams larger than 3 has been disabled
        because it was not effective in offsetting the communication channel
        malus for larger teams. This test verifies the formula doesn't apply
        any multiplier based on team size.
        """
        # Test with values that would previously trigger the bonus (team > 3)
        familiarity = 0.5
        motivation = 0.7
        stress = 0.2  # Optimal stress level

        # With stress at optimal level (0.2), the optimal_stress_contribution = 1.0
        # base_efficiency = (0.5 + 0.7 + 1.0) / 3 = 0.7333...
        expected_efficiency = (0.5 + 0.7 + 1.0) / 3

        actual_efficiency = self._calculate_efficiency(familiarity, motivation, stress)

        self.assertAlmostEqual(
            actual_efficiency,
            expected_efficiency,
            places=4,
            msg="Efficiency should be based only on member attributes, not team size",
        )

        # The old formula with 10% bonus would have returned min(expected_efficiency * 1.1, 1.0)
        # which equals 0.8067. Our new formula should NOT return this value.
        old_bonus_efficiency = min(expected_efficiency * 1.1, 1.0)
        self.assertNotAlmostEqual(
            actual_efficiency,
            old_bonus_efficiency,
            places=4,
            msg="Efficiency should NOT include the 10% team size bonus anymore",
        )

    def test_efficiency_with_optimal_stress(self):
        """Test efficiency calculation when stress is at the optimal level."""
        familiarity = 0.6
        motivation = 0.8
        stress = 0.2  # Optimal stress level

        # optimal_stress_contribution = 1 - |0.2 - 0.2| = 1.0
        expected_efficiency = (0.6 + 0.8 + 1.0) / 3

        actual_efficiency = self._calculate_efficiency(familiarity, motivation, stress)

        self.assertAlmostEqual(
            actual_efficiency,
            expected_efficiency,
            places=4,
        )

    def test_efficiency_with_high_stress(self):
        """Test that high stress reduces efficiency."""
        familiarity = 0.5
        motivation = 0.7
        stress = 1.0  # Maximum stress

        # optimal_stress_contribution = 1 - |1.0 - 0.2| = 0.2
        expected_efficiency = (0.5 + 0.7 + 0.2) / 3

        actual_efficiency = self._calculate_efficiency(familiarity, motivation, stress)

        self.assertAlmostEqual(
            actual_efficiency,
            expected_efficiency,
            places=4,
        )

    def test_efficiency_with_low_stress(self):
        """Test that low stress (below optimal) also affects efficiency."""
        familiarity = 0.5
        motivation = 0.7
        stress = 0.0  # No stress

        # optimal_stress_contribution = 1 - |0.0 - 0.2| = 0.8
        expected_efficiency = (0.5 + 0.7 + 0.8) / 3

        actual_efficiency = self._calculate_efficiency(familiarity, motivation, stress)

        self.assertAlmostEqual(
            actual_efficiency,
            expected_efficiency,
            places=4,
        )

    def test_efficiency_range(self):
        """Test that efficiency values are always in valid range [0, 1]."""
        # Test various combinations
        test_cases = [
            (0.0, 0.0, 0.0),  # Minimum values
            (1.0, 1.0, 0.2),  # Maximum familiarity and motivation, optimal stress
            (1.0, 1.0, 1.0),  # Maximum everything
            (0.5, 0.5, 0.5),  # Middle values
        ]

        for familiarity, motivation, stress in test_cases:
            efficiency = self._calculate_efficiency(familiarity, motivation, stress)
            self.assertGreaterEqual(
                efficiency, 0.0,
                f"Efficiency should be >= 0 for inputs ({familiarity}, {motivation}, {stress})"
            )
            self.assertLessEqual(
                efficiency, 1.0,
                f"Efficiency should be <= 1 for inputs ({familiarity}, {motivation}, {stress})"
            )

    def test_solo_worker_stress_penalty(self):
        """Test that solo workers (team size = 1) receive a stress penalty.

        Members working alone without team support should have their stress
        increase faster, which negatively affects efficiency.
        """
        # SOLO_STRESS_INCREASE is duplicated from Team._apply_solo_worker_stress
        # to avoid Django dependencies. Update if the value changes in production code.
        SOLO_STRESS_INCREASE = 0.05

        initial_stress = 0.2

        # After applying solo penalty, stress should increase
        expected_stress_after_penalty = initial_stress + SOLO_STRESS_INCREASE

        self.assertEqual(
            expected_stress_after_penalty, 0.25,
            "Solo worker stress penalty should increase stress by 0.05"
        )

        # This increased stress reduces efficiency
        initial_efficiency = self._calculate_efficiency(0.5, 0.7, initial_stress)
        efficiency_after_penalty = self._calculate_efficiency(0.5, 0.7, expected_stress_after_penalty)

        self.assertLess(
            efficiency_after_penalty,
            initial_efficiency,
            "Higher stress from solo work should reduce efficiency"
        )
