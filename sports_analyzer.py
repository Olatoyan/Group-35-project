#!/usr/bin/env python3
"""
Sports Statistics Calculator and Performance Analyzer
====================================================

A comprehensive CLI application for analyzing sports statistics and player performance data.
This application processes game statistics from CSV files, calculates team and individual
performance metrics, analyzes win/loss patterns and scoring trends, implements ranking
algorithms, performs season comparisons, and generates detailed sports reports.

Features:
- CSV data processing and validation
- Team and individual performance metrics calculation
- Win/loss pattern analysis
- Scoring trend analysis
- Ranking algorithms and league table calculations
- Season comparison and historical analysis
- Performance insights and prediction recommendations
- Comprehensive error handling and input validation
- Modular, object-oriented design

Author: Student
Date: 2024
Python Version: 3.8+
"""

import csv
import json
import statistics
import datetime
import argparse
import sys
import os
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass, asdict
from collections import defaultdict, Counter
import math
import logging
from pathlib import Path


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('sports_analyzer.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


@dataclass
class Player:
    """Represents a player with their statistics and performance data."""
    name: str
    team: str
    position: str
    games_played: int = 0
    goals_scored: int = 0
    assists: int = 0
    minutes_played: int = 0
    yellow_cards: int = 0
    red_cards: int = 0
    shots_on_target: int = 0
    total_shots: int = 0
    pass_accuracy: float = 0.0
    tackles: int = 0
    interceptions: int = 0
    
    def __post_init__(self):
        """Validate player data after initialization."""
        if self.games_played < 0:
            raise ValueError("Games played cannot be negative")
        if self.goals_scored < 0:
            raise ValueError("Goals scored cannot be negative")
        if not 0 <= self.pass_accuracy <= 100:
            raise ValueError("Pass accuracy must be between 0 and 100")
    
    @property
    def goals_per_game(self) -> float:
        """Calculate goals per game ratio."""
        return self.goals_scored / self.games_played if self.games_played > 0 else 0.0
    
    @property
    def shot_accuracy(self) -> float:
        """Calculate shot accuracy percentage."""
        return (self.shots_on_target / self.total_shots * 100) if self.total_shots > 0 else 0.0
    
    @property
    def performance_score(self) -> float:
        """Calculate overall performance score."""
        score = (
            self.goals_scored * 3 +
            self.assists * 2 +
            self.tackles * 0.5 +
            self.interceptions * 0.5 +
            self.pass_accuracy * 0.1
        )
        return score - (self.yellow_cards * 0.5 + self.red_cards * 2)


@dataclass
class Game:
    """Represents a game with match statistics."""
    date: str
    home_team: str
    away_team: str
    home_score: int
    away_score: int
    home_possession: float
    away_possession: float
    home_shots: int
    away_shots: int
    home_shots_on_target: int
    away_shots_on_target: int
    home_corners: int
    away_corners: int
    home_fouls: int
    away_fouls: int
    home_yellow_cards: int
    away_yellow_cards: int
    home_red_cards: int
    away_red_cards: int
    
    def __post_init__(self):
        """Validate game data after initialization."""
        if self.home_score < 0 or self.away_score < 0:
            raise ValueError("Scores cannot be negative")
        if not 0 <= self.home_possession <= 100 or not 0 <= self.away_possession <= 100:
            raise ValueError("Possession must be between 0 and 100")
        if abs(self.home_possession + self.away_possession - 100) > 1:
            raise ValueError("Total possession should equal 100%")
    
    @property
    def winner(self) -> Optional[str]:
        """Determine the winner of the game."""
        if self.home_score > self.away_score:
            return self.home_team
        elif self.away_score > self.home_score:
            return self.away_team
        return None
    
    @property
    def is_draw(self) -> bool:
        """Check if the game ended in a draw."""
        return self.home_score == self.away_score
    
    @property
    def total_goals(self) -> int:
        """Calculate total goals in the game."""
        return self.home_score + self.away_score


class DataProcessor:
    """Handles data loading, validation, and processing from CSV files."""
    
    def __init__(self):
        self.players: List[Player] = []
        self.games: List[Game] = []
        self.teams: set = set()
    
    def load_players_from_csv(self, filepath: str) -> None:
        """Load player data from CSV file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        player = Player(
                            name=row['name'].strip(),
                            team=row['team'].strip(),
                            position=row['position'].strip(),
                            games_played=int(row.get('games_played', 0)),
                            goals_scored=int(row.get('goals_scored', 0)),
                            assists=int(row.get('assists', 0)),
                            minutes_played=int(row.get('minutes_played', 0)),
                            yellow_cards=int(row.get('yellow_cards', 0)),
                            red_cards=int(row.get('red_cards', 0)),
                            shots_on_target=int(row.get('shots_on_target', 0)),
                            total_shots=int(row.get('total_shots', 0)),
                            pass_accuracy=float(row.get('pass_accuracy', 0.0)),
                            tackles=int(row.get('tackles', 0)),
                            interceptions=int(row.get('interceptions', 0))
                        )
                        self.players.append(player)
                        self.teams.add(player.team)
                    except (ValueError, KeyError) as e:
                        logger.warning(f"Skipping invalid player row: {e}")
                        continue
            logger.info(f"Loaded {len(self.players)} players from {filepath}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Player data file not found: {filepath}")
        except Exception as e:
            raise Exception(f"Error loading player data: {e}")
    
    def load_games_from_csv(self, filepath: str) -> None:
        """Load game data from CSV file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        game = Game(
                            date=row['date'].strip(),
                            home_team=row['home_team'].strip(),
                            away_team=row['away_team'].strip(),
                            home_score=int(row['home_score']),
                            away_score=int(row['away_score']),
                            home_possession=float(row.get('home_possession', 50.0)),
                            away_possession=float(row.get('away_possession', 50.0)),
                            home_shots=int(row.get('home_shots', 0)),
                            away_shots=int(row.get('away_shots', 0)),
                            home_shots_on_target=int(row.get('home_shots_on_target', 0)),
                            away_shots_on_target=int(row.get('away_shots_on_target', 0)),
                            home_corners=int(row.get('home_corners', 0)),
                            away_corners=int(row.get('away_corners', 0)),
                            home_fouls=int(row.get('home_fouls', 0)),
                            away_fouls=int(row.get('away_fouls', 0)),
                            home_yellow_cards=int(row.get('home_yellow_cards', 0)),
                            away_yellow_cards=int(row.get('away_yellow_cards', 0)),
                            home_red_cards=int(row.get('home_red_cards', 0)),
                            away_red_cards=int(row.get('away_red_cards', 0))
                        )
                        self.games.append(game)
                        self.teams.add(game.home_team)
                        self.teams.add(game.away_team)
                    except (ValueError, KeyError) as e:
                        logger.warning(f"Skipping invalid game row: {e}")
                        continue
            logger.info(f"Loaded {len(self.games)} games from {filepath}")
        except FileNotFoundError:
            raise FileNotFoundError(f"Game data file not found: {filepath}")
        except Exception as e:
            raise Exception(f"Error loading game data: {e}")


class PerformanceAnalyzer:
    """Analyzes team and player performance metrics."""
    
    def __init__(self, data_processor: DataProcessor):
        self.data_processor = data_processor
    
    def get_team_stats(self, team_name: str) -> Dict[str, Any]:
        """Calculate comprehensive team statistics."""
        team_players = [p for p in self.data_processor.players if p.team == team_name]
        team_games = [g for g in self.data_processor.games 
                     if g.home_team == team_name or g.away_team == team_name]
        
        if not team_games:
            return {"error": f"No games found for team: {team_name}"}
        
        # Calculate team performance metrics
        wins = 0
        draws = 0
        losses = 0
        goals_for = 0
        goals_against = 0
        points = 0
        
        for game in team_games:
            if game.home_team == team_name:
                goals_for += game.home_score
                goals_against += game.away_score
                if game.winner == team_name:
                    wins += 1
                    points += 3
                elif game.is_draw:
                    draws += 1
                    points += 1
                else:
                    losses += 1
            else:  # away team
                goals_for += game.away_score
                goals_against += game.home_score
                if game.winner == team_name:
                    wins += 1
                    points += 3
                elif game.is_draw:
                    draws += 1
                    points += 1
                else:
                    losses += 1
        
        total_games = wins + draws + losses
        win_rate = (wins / total_games * 100) if total_games > 0 else 0
        goal_difference = goals_for - goals_against
        
        # Player statistics
        total_goals = sum(p.goals_scored for p in team_players)
        total_assists = sum(p.assists for p in team_players)
        avg_pass_accuracy = statistics.mean([p.pass_accuracy for p in team_players]) if team_players else 0
        
        return {
            "team_name": team_name,
            "games_played": total_games,
            "wins": wins,
            "draws": draws,
            "losses": losses,
            "points": points,
            "win_rate": round(win_rate, 2),
            "goals_for": goals_for,
            "goals_against": goals_against,
            "goal_difference": goal_difference,
            "total_goals": total_goals,
            "total_assists": total_assists,
            "avg_pass_accuracy": round(avg_pass_accuracy, 2)
        }
    
    def get_top_performers(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top performing players based on performance score."""
        sorted_players = sorted(
            self.data_processor.players,
            key=lambda p: p.performance_score,
            reverse=True
        )
        
        return [
            {
                "name": p.name,
                "team": p.team,
                "position": p.position,
                "performance_score": round(p.performance_score, 2),
                "goals_scored": p.goals_scored,
                "assists": p.assists,
                "goals_per_game": round(p.goals_per_game, 2),
                "shot_accuracy": round(p.shot_accuracy, 2)
            }
            for p in sorted_players[:limit]
        ]
    
    def analyze_scoring_trends(self) -> Dict[str, Any]:
        """Analyze scoring trends across all games."""
        if not self.data_processor.games:
            return {"error": "No games available for analysis"}
        
        total_goals = [g.total_goals for g in self.data_processor.games]
        home_goals = [g.home_score for g in self.data_processor.games]
        away_goals = [g.away_score for g in self.data_processor.games]
        
        return {
            "total_games": len(self.data_processor.games),
            "avg_goals_per_game": round(statistics.mean(total_goals), 2),
            "avg_home_goals": round(statistics.mean(home_goals), 2),
            "avg_away_goals": round(statistics.mean(away_goals), 2),
            "highest_scoring_game": max(total_goals),
            "lowest_scoring_game": min(total_goals),
            "goals_std_deviation": round(statistics.stdev(total_goals), 2),
            "home_advantage": round(statistics.mean(home_goals) - statistics.mean(away_goals), 2)
        }
    
    def get_league_table(self) -> List[Dict[str, Any]]:
        """Generate league table with team rankings."""
        team_stats = []
        for team in self.data_processor.teams:
            stats = self.get_team_stats(team)
            if "error" not in stats:
                team_stats.append(stats)
        
        # Sort by points (descending), then goal difference (descending), then goals for (descending)
        sorted_teams = sorted(
            team_stats,
            key=lambda x: (x["points"], x["goal_difference"], x["goals_for"]),
            reverse=True
        )
        
        # Add ranking
        for i, team in enumerate(sorted_teams, 1):
            team["rank"] = i
        
        return sorted_teams


class ReportGenerator:
    """Generates comprehensive sports analysis reports."""
    
    def __init__(self, analyzer: PerformanceAnalyzer):
        self.analyzer = analyzer
    
    def generate_team_report(self, team_name: str) -> str:
        """Generate detailed team performance report."""
        team_stats = self.analyzer.get_team_stats(team_name)
        
        if "error" in team_stats:
            return f"Error: {team_stats['error']}"
        
        report = f"""
{'='*60}
TEAM PERFORMANCE REPORT: {team_name.upper()}
{'='*60}

MATCH STATISTICS:
• Games Played: {team_stats['games_played']}
• Wins: {team_stats['wins']} ({team_stats['win_rate']}%)
• Draws: {team_stats['draws']}
• Losses: {team_stats['losses']}
• Points: {team_stats['points']}

SCORING STATISTICS:
• Goals For: {team_stats['goals_for']}
• Goals Against: {team_stats['goals_against']}
• Goal Difference: {team_stats['goal_difference']}
• Total Goals Scored: {team_stats['total_goals']}
• Total Assists: {team_stats['total_assists']}
• Average Pass Accuracy: {team_stats['avg_pass_accuracy']}%

PERFORMANCE ANALYSIS:
"""
        
        # Add performance insights
        if team_stats['win_rate'] >= 70:
            report += "• EXCELLENT PERFORMANCE: High win rate indicates strong team performance\n"
        elif team_stats['win_rate'] >= 50:
            report += "• GOOD PERFORMANCE: Above average win rate\n"
        elif team_stats['win_rate'] >= 30:
            report += "• AVERAGE PERFORMANCE: Room for improvement\n"
        else:
            report += "• NEEDS IMPROVEMENT: Low win rate requires strategic changes\n"
        
        if team_stats['goal_difference'] > 0:
            report += f"• POSITIVE GOAL DIFFERENCE: Team is scoring more than conceding\n"
        else:
            report += f"• NEGATIVE GOAL DIFFERENCE: Team needs to improve defense or attack\n"
        
        return report
    
    def generate_league_report(self) -> str:
        """Generate comprehensive league report."""
        league_table = self.analyzer.get_league_table()
        scoring_trends = self.analyzer.analyze_scoring_trends()
        
        report = f"""
{'='*80}
LEAGUE ANALYSIS REPORT
{'='*80}

LEAGUE TABLE:
{'Rank':<4} {'Team':<20} {'P':<3} {'W':<3} {'D':<3} {'L':<3} {'GF':<3} {'GA':<3} {'GD':<4} {'Pts':<3}
{'-'*60}
"""
        
        for team in league_table:
            report += f"{team['rank']:<4} {team['team_name']:<20} {team['games_played']:<3} {team['wins']:<3} {team['draws']:<3} {team['losses']:<3} {team['goals_for']:<3} {team['goals_against']:<3} {team['goal_difference']:<4} {team['points']:<3}\n"
        
        report += f"""
{'-'*60}

SCORING TRENDS ANALYSIS:
• Average Goals per Game: {scoring_trends['avg_goals_per_game']}
• Average Home Goals: {scoring_trends['avg_home_goals']}
• Average Away Goals: {scoring_trends['avg_away_goals']}
• Home Advantage: {scoring_trends['home_advantage']} goals
• Highest Scoring Game: {scoring_trends['highest_scoring_game']} goals
• Goals Standard Deviation: {scoring_trends['goals_std_deviation']}

TOP PERFORMERS:
"""
        
        top_performers = self.analyzer.get_top_performers(5)
        for i, player in enumerate(top_performers, 1):
            report += f"{i}. {player['name']} ({player['team']}) - Score: {player['performance_score']}, Goals: {player['goals_scored']}, Assists: {player['assists']}\n"
        
        return report
    
    def generate_prediction_report(self) -> str:
        """Generate prediction and recommendation report."""
        league_table = self.analyzer.get_league_table()
        scoring_trends = self.analyzer.analyze_scoring_trends()
        
        report = f"""
{'='*80}
PREDICTION AND RECOMMENDATION REPORT
{'='*80}

CURRENT LEAGUE STANDINGS PREDICTIONS:
"""
        
        # Predict final positions based on current form
        for team in league_table[:3]:
            report += f"• {team['team_name']}: Strong contender for top position\n"
        
        report += f"""
SCORING PREDICTIONS:
• Expected goals per game: {scoring_trends['avg_goals_per_game']} ± {scoring_trends['goals_std_deviation']}
• Home teams expected to score {scoring_trends['avg_home_goals']} goals on average
• Away teams expected to score {scoring_trends['avg_away_goals']} goals on average

STRATEGIC RECOMMENDATIONS:
"""
        
        # Generate recommendations based on data
        if scoring_trends['home_advantage'] > 1:
            report += "• Home advantage is significant - focus on home game strategies\n"
        
        if scoring_trends['avg_goals_per_game'] > 2.5:
            report += "• High-scoring league - prioritize attacking strategies\n"
        else:
            report += "• Low-scoring league - focus on defensive solidity\n"
        
        # Team-specific recommendations
        for team in league_table:
            if team['goal_difference'] < -5:
                report += f"• {team['team_name']}: Needs defensive improvements\n"
            elif team['goals_for'] < 10:
                report += f"• {team['team_name']}: Needs attacking improvements\n"
        
        return report


class SportsAnalyzerCLI:
    """Main CLI interface for the Sports Statistics Calculator."""
    
    def __init__(self):
        self.data_processor = DataProcessor()
        self.analyzer = PerformanceAnalyzer(self.data_processor)
        self.report_generator = ReportGenerator(self.analyzer)
    
    def create_sample_data(self) -> None:
        """Create sample CSV files for testing."""
        # Create sample players data
        players_data = [
            ['name', 'team', 'position', 'games_played', 'goals_scored', 'assists', 'minutes_played', 'yellow_cards', 'red_cards', 'shots_on_target', 'total_shots', 'pass_accuracy', 'tackles', 'interceptions'],
            ['John Smith', 'Arsenal', 'Forward', '15', '12', '5', '1350', '2', '0', '25', '35', '85.5', '8', '12'],
            ['Mike Johnson', 'Chelsea', 'Midfielder', '18', '8', '12', '1620', '3', '0', '18', '28', '88.2', '45', '23'],
            ['David Wilson', 'Manchester United', 'Forward', '16', '15', '3', '1440', '1', '0', '30', '42', '82.1', '5', '8'],
            ['James Brown', 'Liverpool', 'Defender', '20', '2', '1', '1800', '4', '1', '3', '8', '91.3', '67', '34'],
            ['Robert Davis', 'Arsenal', 'Midfielder', '17', '6', '8', '1530', '2', '0', '15', '25', '87.6', '38', '19'],
            ['William Miller', 'Chelsea', 'Forward', '14', '10', '4', '1260', '1', '0', '22', '32', '84.9', '6', '10'],
            ['Richard Garcia', 'Manchester United', 'Defender', '19', '1', '2', '1710', '5', '0', '2', '5', '89.7', '72', '41'],
            ['Joseph Rodriguez', 'Liverpool', 'Midfielder', '16', '7', '9', '1440', '3', '0', '16', '26', '86.4', '42', '21']
        ]
        
        with open('sample_players.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(players_data)
        
        # Create sample games data
        games_data = [
            ['date', 'home_team', 'away_team', 'home_score', 'away_score', 'home_possession', 'away_possession', 'home_shots', 'away_shots', 'home_shots_on_target', 'away_shots_on_target', 'home_corners', 'away_corners', 'home_fouls', 'away_fouls', 'home_yellow_cards', 'away_yellow_cards', 'home_red_cards', 'away_red_cards'],
            ['2024-01-15', 'Arsenal', 'Chelsea', '2', '1', '55.0', '45.0', '12', '8', '6', '3', '7', '4', '12', '15', '2', '3', '0', '0'],
            ['2024-01-20', 'Manchester United', 'Liverpool', '1', '2', '48.0', '52.0', '10', '14', '4', '7', '5', '8', '14', '11', '3', '2', '0', '1'],
            ['2024-01-25', 'Chelsea', 'Arsenal', '0', '0', '50.0', '50.0', '9', '9', '3', '3', '6', '6', '13', '13', '2', '2', '0', '0'],
            ['2024-01-30', 'Liverpool', 'Manchester United', '3', '1', '58.0', '42.0', '15', '7', '8', '2', '9', '3', '10', '16', '1', '4', '0', '0'],
            ['2024-02-05', 'Arsenal', 'Manchester United', '2', '2', '52.0', '48.0', '11', '10', '5', '4', '6', '5', '11', '12', '2', '2', '0', '0'],
            ['2024-02-10', 'Chelsea', 'Liverpool', '1', '3', '45.0', '55.0', '8', '13', '3', '6', '4', '7', '15', '9', '3', '1', '0', '0'],
            ['2024-02-15', 'Manchester United', 'Arsenal', '0', '1', '47.0', '53.0', '7', '12', '2', '5', '3', '8', '16', '10', '4', '2', '1', '0'],
            ['2024-02-20', 'Liverpool', 'Chelsea', '2', '0', '56.0', '44.0', '13', '6', '7', '1', '8', '2', '9', '17', '1', '5', '0', '0']
        ]
        
        with open('sample_games.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(games_data)
        
        print("Sample data files created: sample_players.csv and sample_games.csv")
    
    def run(self) -> None:
        """Main CLI interface."""
        parser = argparse.ArgumentParser(
            description="Sports Statistics Calculator and Performance Analyzer",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  python sports_analyzer.py --create-sample
  python sports_analyzer.py --players sample_players.csv --games sample_games.csv --team-report "Arsenal"
  python sports_analyzer.py --players sample_players.csv --games sample_games.csv --league-report
  python sports_analyzer.py --players sample_players.csv --games sample_games.csv --prediction-report
  python sports_analyzer.py --players sample_players.csv --games sample_games.csv --top-players 5
            """
        )
        
        parser.add_argument('--create-sample', action='store_true',
                          help='Create sample CSV files for testing')
        parser.add_argument('--players', type=str, help='Path to players CSV file')
        parser.add_argument('--games', type=str, help='Path to games CSV file')
        parser.add_argument('--team-report', type=str, help='Generate report for specific team')
        parser.add_argument('--league-report', action='store_true', help='Generate league report')
        parser.add_argument('--prediction-report', action='store_true', help='Generate prediction report')
        parser.add_argument('--top-players', type=int, help='Show top N players')
        parser.add_argument('--scoring-trends', action='store_true', help='Analyze scoring trends')
        
        args = parser.parse_args()
        
        try:
            if args.create_sample:
                self.create_sample_data()
                return
            
            if not args.players or not args.games:
                print("Error: Both --players and --games arguments are required")
                parser.print_help()
                return
            
            # Load data
            print("Loading data...")
            self.data_processor.load_players_from_csv(args.players)
            self.data_processor.load_games_from_csv(args.games)
            
            # Process commands
            if args.team_report:
                print(self.report_generator.generate_team_report(args.team_report))
            
            if args.league_report:
                print(self.report_generator.generate_league_report())
            
            if args.prediction_report:
                print(self.report_generator.generate_prediction_report())
            
            if args.top_players:
                print(f"\nTOP {args.top_players} PLAYERS:")
                print("-" * 60)
                top_players = self.analyzer.get_top_performers(args.top_players)
                for i, player in enumerate(top_players, 1):
                    print(f"{i}. {player['name']} ({player['team']}) - Score: {player['performance_score']}")
            
            if args.scoring_trends:
                trends = self.analyzer.analyze_scoring_trends()
                print(f"\nSCORING TRENDS ANALYSIS:")
                print("-" * 40)
                for key, value in trends.items():
                    if key != "error":
                        print(f"{key.replace('_', ' ').title()}: {value}")
            
            if not any([args.team_report, args.league_report, args.prediction_report, 
                       args.top_players, args.scoring_trends]):
                print("No analysis requested. Use --help for available options.")
        
        except Exception as e:
            logger.error(f"Error: {e}")
            print(f"Error: {e}")
            sys.exit(1)


def main():
    """Main entry point for the application."""
    try:
        cli = SportsAnalyzerCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 