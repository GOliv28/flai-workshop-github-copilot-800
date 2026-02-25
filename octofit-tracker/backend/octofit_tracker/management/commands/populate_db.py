from django.core.management.base import BaseCommand
from octofit_tracker.models import OctofitUser, Team, Activity, Leaderboard, Workout
from datetime import date


class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        Workout.objects.all().delete()
        Leaderboard.objects.all().delete()
        Activity.objects.all().delete()
        Team.objects.all().delete()
        OctofitUser.objects.all().delete()

        # Create superhero users (Marvel and DC)
        self.stdout.write('Creating superhero users...')
        users_data = [
            {'username': 'iron_man', 'email': 'tony@avengers.com', 'password': 'pepper123', 'age': 45, 'fitness_level': 'advanced'},
            {'username': 'spider_man', 'email': 'peter@avengers.com', 'password': 'uncle_ben', 'age': 18, 'fitness_level': 'advanced'},
            {'username': 'black_widow', 'email': 'natasha@avengers.com', 'password': 'shield456', 'age': 35, 'fitness_level': 'elite'},
            {'username': 'thor', 'email': 'thor@asgard.com', 'password': 'mjolnir789', 'age': 1500, 'fitness_level': 'elite'},
            {'username': 'batman', 'email': 'bruce@wayneenterprises.com', 'password': 'alfred123', 'age': 38, 'fitness_level': 'elite'},
            {'username': 'superman', 'email': 'clark@dailyplanet.com', 'password': 'krypton456', 'age': 33, 'fitness_level': 'elite'},
            {'username': 'wonder_woman', 'email': 'diana@themyscira.com', 'password': 'amazon789', 'age': 5000, 'fitness_level': 'elite'},
            {'username': 'flash', 'email': 'barry@ccpd.com', 'password': 'speedforce', 'age': 28, 'fitness_level': 'advanced'},
        ]
        users = []
        for u in users_data:
            user = OctofitUser.objects.create(**u)
            users.append(user)
            self.stdout.write(f'  Created user: {user.username}')

        # Create teams
        self.stdout.write('Creating teams...')
        team_marvel = Team.objects.create(name='Team Marvel')
        team_dc = Team.objects.create(name='Team DC')
        self.stdout.write(f'  Created team: {team_marvel.name}')
        self.stdout.write(f'  Created team: {team_dc.name}')

        # Create activities
        self.stdout.write('Creating activities...')
        activities_data = [
            {'user': 'iron_man', 'activity_type': 'suit training', 'duration': 60.0, 'date': date(2024, 1, 10)},
            {'user': 'spider_man', 'activity_type': 'web slinging', 'duration': 45.0, 'date': date(2024, 1, 11)},
            {'user': 'black_widow', 'activity_type': 'martial arts', 'duration': 90.0, 'date': date(2024, 1, 12)},
            {'user': 'thor', 'activity_type': 'hammer workout', 'duration': 120.0, 'date': date(2024, 1, 13)},
            {'user': 'batman', 'activity_type': 'combat training', 'duration': 90.0, 'date': date(2024, 1, 14)},
            {'user': 'superman', 'activity_type': 'flying drills', 'duration': 30.0, 'date': date(2024, 1, 15)},
            {'user': 'wonder_woman', 'activity_type': 'lasso training', 'duration': 75.0, 'date': date(2024, 1, 16)},
            {'user': 'flash', 'activity_type': 'speed running', 'duration': 15.0, 'date': date(2024, 1, 17)},
        ]
        for a in activities_data:
            activity = Activity.objects.create(**a)
            self.stdout.write(f'  Created activity: {activity.user} - {activity.activity_type}')

        # Create leaderboard entries
        self.stdout.write('Creating leaderboard entries...')
        leaderboard_data = [
            {'user': 'iron_man', 'score': 950},
            {'user': 'spider_man', 'score': 870},
            {'user': 'black_widow', 'score': 920},
            {'user': 'thor', 'score': 1000},
            {'user': 'batman', 'score': 980},
            {'user': 'superman', 'score': 990},
            {'user': 'wonder_woman', 'score': 975},
            {'user': 'flash', 'score': 960},
        ]
        for l in leaderboard_data:
            entry = Leaderboard.objects.create(**l)
            self.stdout.write(f'  Created leaderboard entry: {entry.user} - {entry.score}')

        # Create workouts
        self.stdout.write('Creating workouts...')
        workouts_data = [
            {'name': 'Avengers Cardio Blast', 'description': 'High-intensity cardio inspired by Avengers training regimen', 'duration': 45, 'intensity': 'high'},
            {'name': 'Iron Man Strength Circuit', 'description': 'Full body strength training to build an iron physique', 'duration': 60, 'intensity': 'high'},
            {'name': 'Spider Agility Drill', 'description': 'Agility and flexibility workout inspired by Spider-Man', 'duration': 30, 'intensity': 'medium'},
            {'name': 'Bat Cave Endurance', 'description': 'Batman inspired endurance training session', 'duration': 90, 'intensity': 'high'},
            {'name': 'Speed Force Sprint', 'description': 'The Flash inspired sprint intervals for max speed', 'duration': 20, 'intensity': 'extreme'},
            {'name': 'Amazon Warrior Conditioning', 'description': 'Wonder Woman inspired strength and conditioning', 'duration': 75, 'intensity': 'high'},
        ]
        for w in workouts_data:
            workout = Workout.objects.create(**w)
            self.stdout.write(f'  Created workout: {workout.name}')

        self.stdout.write(self.style.SUCCESS('Successfully populated the octofit_db database with superhero test data!'))
