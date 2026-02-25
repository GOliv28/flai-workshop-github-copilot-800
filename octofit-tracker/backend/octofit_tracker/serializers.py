from rest_framework import serializers
from .models import OctofitUser, Team, Activity, Leaderboard, Workout


class OctofitUserSerializer(serializers.ModelSerializer):
    _id = serializers.SerializerMethodField()

    def get__id(self, obj):
        return str(obj._id) if obj._id else None

    class Meta:
        model = OctofitUser
        fields = ['_id', 'username', 'email', 'age', 'fitness_level']


class TeamSerializer(serializers.ModelSerializer):
    _id = serializers.SerializerMethodField()

    def get__id(self, obj):
        return str(obj._id) if obj._id else None

    class Meta:
        model = Team
        fields = ['_id', 'name', 'members']


class ActivitySerializer(serializers.ModelSerializer):
    _id = serializers.SerializerMethodField()

    def get__id(self, obj):
        return str(obj._id) if obj._id else None

    class Meta:
        model = Activity
        fields = ['_id', 'user', 'activity_type', 'duration', 'date']


class LeaderboardSerializer(serializers.ModelSerializer):
    _id = serializers.SerializerMethodField()

    def get__id(self, obj):
        return str(obj._id) if obj._id else None

    class Meta:
        model = Leaderboard
        fields = ['_id', 'user', 'score']


class WorkoutSerializer(serializers.ModelSerializer):
    _id = serializers.SerializerMethodField()

    def get__id(self, obj):
        return str(obj._id) if obj._id else None

    class Meta:
        model = Workout
        fields = ['_id', 'name', 'description', 'duration', 'intensity']
