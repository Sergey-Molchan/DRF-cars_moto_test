from dataclasses import field

from rest_framework import serializers
from vehicle.models import Mileage, Car, Moto
from vehicle.validators import TitleValidator


class MileageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mileage
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):
    last_mileage = serializers.SerializerMethodField()
    mileage = MileageSerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = '__all__'

    def get_last_mileage(self, obj):
        """Точно как в уроке"""
        last_mileage = obj.mileage.first()
        return last_mileage.mileage if last_mileage else 0


class MotoSerializer(serializers.ModelSerializer):
    # И для мотоциклов тоже
    last_mileage = serializers.SerializerMethodField()

    class Meta:
        model = Moto
        fields = '__all__'

    def get_last_mileage(self, obj):
        last_mileage = obj.mileage_set.first()
        return last_mileage.mileage if last_mileage else 0


class MotoMileageSerializer(serializers.ModelSerializer):
    moto = MotoSerializer()
    class Meta:
        model = Mileage
        fields = ("mileage", "year", "moto",)


class MotoCreateSerializer(serializers.ModelSerializer):
    mileage = MileageSerializer(many=True)

    class Meta:
        model = Moto
        fields = '__all__'
        validators = [TitleValidator(field='title')]
        serializers.UniqueTogetherValidator(fields=['title', 'year'], queryset=Moto.objects.all())


        def create(self, validated_data):
            mileage = validated_data.pop('mileage')

            moto_item = Moto.objects.create(**validated_data)

            for i in mileage:
                Mileage.objects.create(**i, moto=moto_item)
