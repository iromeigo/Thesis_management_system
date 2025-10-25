from flask import render_template, redirect, url_for, session
from app.main import bp
from app.models import Notice, Paper, Teacher, Student


@bp.route('/')
def index():
    """首页：为已登录用户展示通知和论文入口/统计"""
    recent_notices = Notice.query.order_by(Notice.create_date.desc()).limit(5).all()

    paper_count = 0
    if session.get('user_type') == 'admin':
        paper_count = Paper.query.count()
    elif session.get('user_type') == 'teacher':
        # 以 teacher_no 统计
        teacher_no = session.get('user_no')
        if teacher_no:
            paper_count = Paper.query.filter_by(teacher_no=teacher_no).count()
    elif session.get('user_type') == 'student':
        student_no = session.get('user_no')
        if student_no:
            paper_count = Paper.query.filter_by(student_no=student_no).count()

    return render_template('main/index.html', recent_notices=recent_notices, paper_count=paper_count)

@bp.route('/about')
def about():
    """关于页面"""
    return render_template('main/about.html')
