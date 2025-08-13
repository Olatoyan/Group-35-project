#!/usr/bin/env python3
"""
Unit Tests for Sports Statistics Calculator and Performance Analyzer
===================================================================

This module contains comprehensive unit tests for all components of the
sports analyzer application, including data validation, performance calculations,
and report generation.

Test Coverage:
- Player and Game data validation
- Performance calculations
- Data processing and CSV loading
- Analysis algorithms
- Report generation
- Error handling and edge cases

Author: Student
Date: 2024
"""

import unittest
import tempfile
import os
import csv
import sys
from unittest.mock import patch, mock_open
from io import StringIO

# Import the classes to test
from sports_analyzer import (
    Player, Game, DataProcessor, PerformanceAnalyzer, 
    ReportGenerator, SportsAnalyzerCLI
)


class TestPlayer(unittest.TestCase):
    """Test cases for Player class."""
    
    def test_player_creation(self):
        """Test basic player creation with valid data."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            games_played=15,
            goals_scored=12,
            assists=5,
            pass_accuracy=85.5
        )
        
        self.assertEqual(player.name, "John Smith")
        self.assertEqual(player.team, "Arsenal")
        self.assertEqual(player.position, "Forward")
        self.assertEqual(player.games_played, 15)
        self.assertEqual(player.goals_scored, 12)
        self.assertEqual(player.assists, 5)
        self.assertEqual(player.pass_accuracy, 85.5)
    
    def test_player_validation_negative_games(self):
        """Test validation for negative games played."""
        with self.assertRaises(ValueError, msg="Games played cannot be negative"):
            Player(
                name="John Smith",
                team="Arsenal",
                position="Forward",
                games_played=-1
            )
    
    def test_player_validation_negative_goals(self):
        """Test validation for negative goals scored."""
        with self.assertRaises(ValueError, msg="Goals scored cannot be negative"):
            Player(
                name="John Smith",
                team="Arsenal",
                position="Forward",
                goals_scored=-1
            )
    
    def test_player_validation_pass_accuracy_range(self):
        """Test validation for pass accuracy range."""
        with self.assertRaises(ValueError, msg="Pass accuracy must be between 0 and 100"):
            Player(
                name="John Smith",
                team="Arsenal",
                position="Forward",
                pass_accuracy=150.0
            )
    
    def test_goals_per_game_calculation(self):
        """Test goals per game calculation."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            games_played=10,
            goals_scored=15
        )
        
        self.assertEqual(player.goals_per_game, 1.5)
    
    def test_goals_per_game_zero_games(self):
        """Test goals per game calculation with zero games."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            games_played=0,
            goals_scored=5
        )
        
        self.assertEqual(player.goals_per_game, 0.0)
    
    def test_shot_accuracy_calculation(self):
        """Test shot accuracy calculation."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            shots_on_target=8,
            total_shots=10
        )
        
        self.assertEqual(player.shot_accuracy, 80.0)
    
    def test_shot_accuracy_zero_shots(self):
        """Test shot accuracy calculation with zero total shots."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            shots_on_target=5,
            total_shots=0
        )
        
        self.assertEqual(player.shot_accuracy, 0.0)
    
    def test_performance_score_calculation(self):
        """Test performance score calculation."""
        player = Player(
            name="John Smith",
            team="Arsenal",
            position="Forward",
            goals_scored=10,
            assists=5,
            tackles=20,
            interceptions=15,
            pass_accuracy=85.0,
            yellow_cards=2,
            red_cards=0
        )
        
        expected_score = (10 * 3) + (5 * 2) + (20 * 0.5) + (15 * 0.5) + (85.0 * 0.1) - (2 * 0.5)
        self.assertEqual(player.performance_score, expected_score)


class TestGame(unittest.TestCase):
    """Test cases for Game class."""
    
    def test_game_creation(self):
        """Test basic game creation with valid data."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=2,
            away_score=1,
            home_possession=55.0,
            away_possession=45.0,
            home_shots=12,
            away_shots=8,
            home_shots_on_target=6,
            away_shots_on_target=3,
            home_corners=7,
            away_corners=4,
            home_fouls=12,
            away_fouls=15,
            home_yellow_cards=2,
            away_yellow_cards=3,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertEqual(game.date, "2024-01-15")
        self.assertEqual(game.home_team, "Arsenal")
        self.assertEqual(game.away_team, "Chelsea")
        self.assertEqual(game.home_score, 2)
        self.assertEqual(game.away_score, 1)
        self.assertEqual(game.home_possession, 55.0)
        self.assertEqual(game.away_possession, 45.0)
    
    def test_game_validation_negative_scores(self):
        """Test validation for negative scores."""
        with self.assertRaises(ValueError, msg="Scores cannot be negative"):
            Game(
                date="2024-01-15",
                home_team="Arsenal",
                away_team="Chelsea",
                home_score=-1,
                away_score=1,
                home_possession=50.0,
                away_possession=50.0,
                home_shots=10,
                away_shots=10,
                home_shots_on_target=5,
                away_shots_on_target=5,
                home_corners=5,
                away_corners=5,
                home_fouls=10,
                away_fouls=10,
                home_yellow_cards=1,
                away_yellow_cards=1,
                home_red_cards=0,
                away_red_cards=0
            )
    
    def test_game_validation_possession_range(self):
        """Test validation for possession range."""
        with self.assertRaises(ValueError, msg="Possession must be between 0 and 100"):
            Game(
                date="2024-01-15",
                home_team="Arsenal",
                away_team="Chelsea",
                home_score=1,
                away_score=1,
                home_possession=150.0,
                away_possession=50.0,
                home_shots=10,
                away_shots=10,
                home_shots_on_target=5,
                away_shots_on_target=5,
                home_corners=5,
                away_corners=5,
                home_fouls=10,
                away_fouls=10,
                home_yellow_cards=1,
                away_yellow_cards=1,
                home_red_cards=0,
                away_red_cards=0
            )
    
    def test_game_validation_possession_total(self):
        """Test validation for possession total."""
        with self.assertRaises(ValueError, msg="Total possession should equal 100%"):
            Game(
                date="2024-01-15",
                home_team="Arsenal",
                away_team="Chelsea",
                home_score=1,
                away_score=1,
                home_possession=60.0,
                away_possession=50.0,
                home_shots=10,
                away_shots=10,
                home_shots_on_target=5,
                away_shots_on_target=5,
                home_corners=5,
                away_corners=5,
                home_fouls=10,
                away_fouls=10,
                home_yellow_cards=1,
                away_yellow_cards=1,
                home_red_cards=0,
                away_red_cards=0
            )
    
    def test_winner_determination_home_win(self):
        """Test winner determination for home team win."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=2,
            away_score=1,
            home_possession=55.0,
            away_possession=45.0,
            home_shots=12,
            away_shots=8,
            home_shots_on_target=6,
            away_shots_on_target=3,
            home_corners=7,
            away_corners=4,
            home_fouls=12,
            away_fouls=15,
            home_yellow_cards=2,
            away_yellow_cards=3,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertEqual(game.winner, "Arsenal")
    
    def test_winner_determination_away_win(self):
        """Test winner determination for away team win."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=1,
            away_score=2,
            home_possession=55.0,
            away_possession=45.0,
            home_shots=10,
            away_shots=12,
            home_shots_on_target=4,
            away_shots_on_target=6,
            home_corners=5,
            away_corners=6,
            home_fouls=12,
            away_fouls=15,
            home_yellow_cards=2,
            away_yellow_cards=3,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertEqual(game.winner, "Chelsea")
    
    def test_winner_determination_draw(self):
        """Test winner determination for draw."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=1,
            away_score=1,
            home_possession=50.0,
            away_possession=50.0,
            home_shots=10,
            away_shots=10,
            home_shots_on_target=5,
            away_shots_on_target=5,
            home_corners=5,
            away_corners=5,
            home_fouls=10,
            away_fouls=10,
            home_yellow_cards=1,
            away_yellow_cards=1,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertIsNone(game.winner)
    
    def test_is_draw_true(self):
        """Test is_draw property for draw game."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=1,
            away_score=1,
            home_possession=50.0,
            away_possession=50.0,
            home_shots=10,
            away_shots=10,
            home_shots_on_target=5,
            away_shots_on_target=5,
            home_corners=5,
            away_corners=5,
            home_fouls=10,
            away_fouls=10,
            home_yellow_cards=1,
            away_yellow_cards=1,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertTrue(game.is_draw)
    
    def test_is_draw_false(self):
        """Test is_draw property for non-draw game."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=2,
            away_score=1,
            home_possession=55.0,
            away_possession=45.0,
            home_shots=12,
            away_shots=8,
            home_shots_on_target=6,
            away_shots_on_target=3,
            home_corners=7,
            away_corners=4,
            home_fouls=12,
            away_fouls=15,
            home_yellow_cards=2,
            away_yellow_cards=3,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertFalse(game.is_draw)
    
    def test_total_goals_calculation(self):
        """Test total goals calculation."""
        game = Game(
            date="2024-01-15",
            home_team="Arsenal",
            away_team="Chelsea",
            home_score=3,
            away_score=2,
            home_possession=55.0,
            away_possession=45.0,
            home_shots=15,
            away_shots=10,
            home_shots_on_target=8,
            away_shots_on_target=5,
            home_corners=8,
            away_corners=5,
            home_fouls=12,
            away_fouls=15,
            home_yellow_cards=2,
            away_yellow_cards=3,
            home_red_cards=0,
            away_red_cards=0
        )
        
        self.assertEqual(game.total_goals, 5)


class TestDataProcessor(unittest.TestCase):
    """Test cases for DataProcessor class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = DataProcessor()
    
    def test_initialization(self):
        """Test DataProcessor initialization."""
        self.assertEqual(len(self.processor.players), 0)
        self.assertEqual(len(self.processor.games), 0)
        self.assertEqual(len(self.processor.teams), 0)
    
    def test_load_players_from_csv_valid_data(self):
        """Test loading valid player data from CSV."""
        csv_data = """name,team,position,games_played,goals_scored,assists,pass_accuracy
John Smith,Arsenal,Forward,15,12,5,85.5
Mike Johnson,Chelsea,Midfielder,18,8,12,88.2"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            f.write(csv_data)
            temp_file = f.name
        
        try:
            self.processor.load_players_from_csv(temp_file)
            
            self.assertEqual(len(self.processor.players), 2)
            self.assertEqual(self.processor.players[0].name, "John Smith")
            self.assertEqual(self.processor.players[0].team, "Arsenal")
            self.assertEqual(self.processor.players[1].name, "Mike Johnson")
            self.assertEqual(self.processor.players[1].team, "Chelsea")
            self.assertEqual(len(self.processor.teams), 2)
            self.assertIn("Arsenal", self.processor.teams)
            self.assertIn("Chelsea", self.processor.teams)
        finally:
            os.unlink(temp_file)
    
    def test_load_players_from_csv_invalid_data(self):
        """Test loading player data with invalid values."""
        csv_data = """name,team,position,games_played,goals_scored,assists,pass_accuracy
John Smith,Arsenal,Forward,-1,12,5,85.5
Mike Johnson,Chelsea,Midfielder,18,8,12,150.0"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            f.write(csv_data)
            temp_file = f.name
        
        try:
            # Should skip invalid rows but not crash
            self.processor.load_players_from_csv(temp_file)
            self.assertEqual(len(self.processor.players), 0)
        finally:
            os.unlink(temp_file)
    
    def test_load_players_from_csv_missing_file(self):
        """Test loading players from non-existent file."""
        with self.assertRaises(FileNotFoundError):
            self.processor.load_players_from_csv("nonexistent_file.csv")
    
    def test_load_games_from_csv_valid_data(self):
        """Test loading valid game data from CSV."""
        csv_data = """date,home_team,away_team,home_score,away_score,home_possession,away_possession
2024-01-15,Arsenal,Chelsea,2,1,55.0,45.0
2024-01-20,Manchester United,Liverpool,1,2,48.0,52.0"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            f.write(csv_data)
            temp_file = f.name
        
        try:
            self.processor.load_games_from_csv(temp_file)
            
            self.assertEqual(len(self.processor.games), 2)
            self.assertEqual(self.processor.games[0].home_team, "Arsenal")
            self.assertEqual(self.processor.games[0].away_team, "Chelsea")
            self.assertEqual(self.processor.games[1].home_team, "Manchester United")
            self.assertEqual(self.processor.games[1].away_team, "Liverpool")
            self.assertEqual(len(self.processor.teams), 4)
        finally:
            os.unlink(temp_file)
    
    def test_load_games_from_csv_invalid_data(self):
        """Test loading game data with invalid values."""
        csv_data = """date,home_team,away_team,home_score,away_score,home_possession,away_possession
2024-01-15,Arsenal,Chelsea,-1,1,55.0,45.0
2024-01-20,Manchester United,Liverpool,1,2,60.0,50.0"""
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
            f.write(csv_data)
            temp_file = f.name
        
        try:
            # Should skip invalid rows but not crash
            self.processor.load_games_from_csv(temp_file)
            self.assertEqual(len(self.processor.games), 0)
        finally:
            os.unlink(temp_file)


class TestPerformanceAnalyzer(unittest.TestCase):
    """Test cases for PerformanceAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = DataProcessor()
        self.analyzer = PerformanceAnalyzer(self.processor)
        
        # Add sample data
        self.processor.players = [
            Player("John Smith", "Arsenal", "Forward", 15, 12, 5, pass_accuracy=85.5),
            Player("Mike Johnson", "Chelsea", "Midfielder", 18, 8, 12, pass_accuracy=88.2),
            Player("David Wilson", "Arsenal", "Forward", 16, 15, 3, pass_accuracy=82.1)
        ]
        
        self.processor.games = [
            Game("2024-01-15", "Arsenal", "Chelsea", 2, 1, 55.0, 45.0, 12, 8, 6, 3, 7, 4, 12, 15, 2, 3, 0, 0),
            Game("2024-01-20", "Chelsea", "Arsenal", 0, 0, 50.0, 50.0, 9, 9, 3, 3, 6, 6, 13, 13, 2, 2, 0, 0),
            Game("2024-01-25", "Arsenal", "Manchester United", 3, 1, 58.0, 42.0, 15, 7, 8, 2, 9, 3, 10, 16, 1, 4, 0, 0)
        ]
        
        self.processor.teams = {"Arsenal", "Chelsea", "Manchester United"}
    
    def test_get_team_stats_valid_team(self):
        """Test getting team statistics for valid team."""
        stats = self.analyzer.get_team_stats("Arsenal")
        
        self.assertEqual(stats["team_name"], "Arsenal")
        self.assertEqual(stats["games_played"], 3)
        self.assertEqual(stats["wins"], 2)
        self.assertEqual(stats["draws"], 1)
        self.assertEqual(stats["losses"], 0)
        self.assertEqual(stats["points"], 7)
        self.assertEqual(stats["goals_for"], 5)
        self.assertEqual(stats["goals_against"], 2)
        self.assertEqual(stats["goal_difference"], 3)
        self.assertEqual(stats["total_goals"], 27)  # Sum of all Arsenal players' goals
        self.assertEqual(stats["total_assists"], 8)  # Sum of all Arsenal players' assists
    
    def test_get_team_stats_invalid_team(self):
        """Test getting team statistics for non-existent team."""
        stats = self.analyzer.get_team_stats("NonExistentTeam")
        
        self.assertIn("error", stats)
        self.assertIn("No games found", stats["error"])
    
    def test_get_top_performers(self):
        """Test getting top performers."""
        top_players = self.analyzer.get_top_performers(2)
        
        self.assertEqual(len(top_players), 2)
        # David Wilson should be first (15 goals * 3 = 45 points)
        self.assertEqual(top_players[0]["name"], "David Wilson")
        self.assertEqual(top_players[0]["goals_scored"], 15)
        # Mike Johnson should be second (8 goals * 3 + 12 assists * 2 = 48 points)
        self.assertEqual(top_players[1]["name"], "Mike Johnson")
        self.assertEqual(top_players[1]["goals_scored"], 8)
    
    def test_analyze_scoring_trends(self):
        """Test scoring trends analysis."""
        trends = self.analyzer.analyze_scoring_trends()
        
        self.assertEqual(trends["total_games"], 3)
        self.assertEqual(trends["avg_goals_per_game"], 2.33)  # (3+0+4)/3
        self.assertEqual(trends["avg_home_goals"], 1.67)  # (2+0+3)/3
        self.assertEqual(trends["avg_away_goals"], 0.67)  # (1+0+1)/3
        self.assertEqual(trends["highest_scoring_game"], 4)  # 3+1
        self.assertEqual(trends["lowest_scoring_game"], 0)  # 0+0
        self.assertEqual(trends["home_advantage"], 1.0)  # 1.67 - 0.67
    
    def test_analyze_scoring_trends_no_games(self):
        """Test scoring trends analysis with no games."""
        self.processor.games = []
        trends = self.analyzer.analyze_scoring_trends()
        
        self.assertIn("error", trends)
        self.assertIn("No games available", trends["error"])
    
    def test_get_league_table(self):
        """Test league table generation."""
        league_table = self.analyzer.get_league_table()
        
        self.assertEqual(len(league_table), 3)
        
        # Arsenal should be first (7 points)
        self.assertEqual(league_table[0]["team_name"], "Arsenal")
        self.assertEqual(league_table[0]["rank"], 1)
        self.assertEqual(league_table[0]["points"], 7)
        
        # Chelsea should be second (1 point from draw)
        self.assertEqual(league_table[1]["team_name"], "Chelsea")
        self.assertEqual(league_table[1]["rank"], 2)
        self.assertEqual(league_table[1]["points"], 1)
        
        # Manchester United should be third (0 points)
        self.assertEqual(league_table[2]["team_name"], "Manchester United")
        self.assertEqual(league_table[2]["rank"], 3)
        self.assertEqual(league_table[2]["points"], 0)


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = DataProcessor()
        self.analyzer = PerformanceAnalyzer(self.processor)
        self.report_generator = ReportGenerator(self.analyzer)
        
        # Add sample data
        self.processor.players = [
            Player("John Smith", "Arsenal", "Forward", 15, 12, 5, pass_accuracy=85.5),
            Player("David Wilson", "Arsenal", "Forward", 16, 15, 3, pass_accuracy=82.1)
        ]
        
        self.processor.games = [
            Game("2024-01-15", "Arsenal", "Chelsea", 2, 1, 55.0, 45.0, 12, 8, 6, 3, 7, 4, 12, 15, 2, 3, 0, 0),
            Game("2024-01-20", "Chelsea", "Arsenal", 0, 0, 50.0, 50.0, 9, 9, 3, 3, 6, 6, 13, 13, 2, 2, 0, 0),
            Game("2024-01-25", "Arsenal", "Manchester United", 3, 1, 58.0, 42.0, 15, 7, 8, 2, 9, 3, 10, 16, 1, 4, 0, 0)
        ]
        
        self.processor.teams = {"Arsenal", "Chelsea", "Manchester United"}
    
    def test_generate_team_report_valid_team(self):
        """Test team report generation for valid team."""
        report = self.report_generator.generate_team_report("Arsenal")
        
        self.assertIn("TEAM PERFORMANCE REPORT: ARSENAL", report)
        self.assertIn("Games Played: 3", report)
        self.assertIn("Wins: 2", report)
        self.assertIn("Points: 7", report)
        self.assertIn("Goals For: 5", report)
        self.assertIn("Goals Against: 2", report)
        self.assertIn("GOOD PERFORMANCE", report)  # 66.67% win rate (not quite 70%)
    
    def test_generate_team_report_invalid_team(self):
        """Test team report generation for invalid team."""
        report = self.report_generator.generate_team_report("NonExistentTeam")
        
        self.assertIn("Error:", report)
        self.assertIn("No games found", report)
    
    def test_generate_league_report(self):
        """Test league report generation."""
        report = self.report_generator.generate_league_report()
        
        self.assertIn("LEAGUE ANALYSIS REPORT", report)
        self.assertIn("LEAGUE TABLE:", report)
        self.assertIn("Arsenal", report)
        self.assertIn("Chelsea", report)
        self.assertIn("Manchester United", report)
        self.assertIn("SCORING TRENDS ANALYSIS:", report)
        self.assertIn("TOP PERFORMERS:", report)
    
    def test_generate_prediction_report(self):
        """Test prediction report generation."""
        report = self.report_generator.generate_prediction_report()
        
        self.assertIn("PREDICTION AND RECOMMENDATION REPORT", report)
        self.assertIn("CURRENT LEAGUE STANDINGS PREDICTIONS:", report)
        self.assertIn("SCORING PREDICTIONS:", report)
        self.assertIn("STRATEGIC RECOMMENDATIONS:", report)


class TestSportsAnalyzerCLI(unittest.TestCase):
    """Test cases for SportsAnalyzerCLI class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.cli = SportsAnalyzerCLI()
    
    def test_create_sample_data(self):
        """Test sample data creation."""
        with patch('builtins.open', mock_open()) as mock_file:
            self.cli.create_sample_data()
            
            # Should have called open twice (for players and games files)
            self.assertEqual(mock_file.call_count, 2)
    
    @patch('sys.argv', ['sports_analyzer.py', '--create-sample'])
    def test_cli_create_sample(self):
        """Test CLI with create-sample argument."""
        with patch('builtins.print') as mock_print:
            self.cli.run()
            mock_print.assert_called_with("Sample data files created: sample_players.csv and sample_games.csv")
    
    @patch('sys.argv', ['sports_analyzer.py', '--help'])
    def test_cli_help(self):
        """Test CLI help output."""
        with patch('argparse.ArgumentParser.print_help') as mock_help:
            with self.assertRaises(SystemExit):
                self.cli.run()
            mock_help.assert_called()
    
    @patch('sys.argv', ['sports_analyzer.py'])
    def test_cli_no_arguments(self):
        """Test CLI with no arguments."""
        with patch('builtins.print') as mock_print:
            self.cli.run()
            mock_print.assert_called_with("Error: Both --players and --games arguments are required")


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete application."""
    
    def test_complete_workflow(self):
        """Test complete workflow from data loading to report generation."""
        # Create sample data
        cli = SportsAnalyzerCLI()
        cli.create_sample_data()
        
        # Load data
        cli.data_processor.load_players_from_csv('sample_players.csv')
        cli.data_processor.load_games_from_csv('sample_games.csv')
        
        # Verify data loaded correctly
        self.assertGreater(len(cli.data_processor.players), 0)
        self.assertGreater(len(cli.data_processor.games), 0)
        self.assertGreater(len(cli.data_processor.teams), 0)
        
        # Test analysis
        team_stats = cli.analyzer.get_team_stats("Arsenal")
        self.assertNotIn("error", team_stats)
        
        league_table = cli.analyzer.get_league_table()
        self.assertGreater(len(league_table), 0)
        
        scoring_trends = cli.analyzer.analyze_scoring_trends()
        self.assertNotIn("error", scoring_trends)
        
        # Test report generation
        team_report = cli.report_generator.generate_team_report("Arsenal")
        self.assertIn("ARSENAL", team_report)  # Report uses uppercase team name
        
        league_report = cli.report_generator.generate_league_report()
        self.assertIn("LEAGUE ANALYSIS REPORT", league_report)
        
        # Clean up
        if os.path.exists('sample_players.csv'):
            os.remove('sample_players.csv')
        if os.path.exists('sample_games.csv'):
            os.remove('sample_games.csv')


if __name__ == '__main__':
    # Run the tests
    unittest.main(verbosity=2) 