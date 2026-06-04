from alarm_clock.manager import AlarmManager


def test_create_alarm():
    manager = AlarmManager()

    alarm = manager.create_alarm(
        10,
        20,
        30
    )

    assert alarm.id == 1
    assert len(manager.alarms) == 1


def test_delete_alarm():
    manager = AlarmManager()

    alarm = manager.create_alarm(
        10,
        20,
        30
    )

    assert manager.delete_alarm(
        alarm.id
    )

    assert len(manager.alarms) == 0


def test_list_alarms():
    manager = AlarmManager()

    manager.create_alarm(
        1,
        2,
        3
    )

    assert len(
        manager.list_alarms()
    ) == 1