from celery import Celery
from celery.signals import before_task_publish

from select_course.source.code import (
    PhysicalEducationCourseSelector,
    PublicChoiceCourseSelector,
    set_session,
    SessionManager
)


backend = 'redis://127.0.0.1:6379/1'
broker = 'redis://127.0.0.1:6379/2'

application = Celery('select_course', backend=backend, broker=broker)


@application.task(name='select_course.tasks.physical_education_task')
def physical_education_task(conditions, username, password):
    """
    体育课选课任务
    :param conditions:
    :param username:
    :param password:
    :return:
    """
    manager = SessionManager(username)
    cookie_string = manager.get(b'8')
    for condition in conditions:
        selector = PhysicalEducationCourseSelector(condition, username, cookie_string, 8)
        result = selector.select()
        if result == 1:
            selector.log.set_others('task_status', f'{condition} 成功')
            return username + '选课成功' + condition
        else:
            selector.log.set_others('task_status', f'{condition} 失败')
    manager.close()


@application.task(name='select_course.tasks.public_choice_task')
def public_choice_task(conditions, username, password):
    """
    公选课选课任务
    :param conditions:
    :param username:
    :param password:
    :return:
    """
    manager = SessionManager(username)
    cookie_string = manager.get(b'5')
    for condition in conditions:
        selector = PublicChoiceCourseSelector(condition, username, cookie_string, 5)
        result = selector.select()
        if result == 1:
            selector.log.set_others('task_status', f'{condition} 成功')
            return username + '选课成功' + condition
        else:
            selector.log.set_others('task_status', f'{condition} 失败')


@before_task_publish.connect
def before_task_publish_handler(sender=None, headers=None, body=None, **kwargs):
    params = body[0]
    username = params[1]
    manager = SessionManager(username)
    if not manager.has_sessions():
        set_session(username, params[2])
    manager.close()


if __name__ == '__main__':
    # physical_education_task(['足球', '珍珠'], '2204425143', '-+52th20040218*')
    public_choice_task(['5600214a087'], '2204425143', '-+52th20040218*')
