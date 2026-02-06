from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import AttendanceForm, ResultForm, SchoolClassForm, StudentForm, SubjectForm, TeacherForm
from .models import Attendance, Result, SchoolClass, Student, Subject, Teacher


class StaffRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)


class DashboardView(StaffRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                'student_count': Student.objects.count(),
                'teacher_count': Teacher.objects.count(),
                'class_count': SchoolClass.objects.count(),
                'subject_count': Subject.objects.count(),
                'attendance_summary': Attendance.objects.values('status').annotate(total=Count('id')),
                'average_marks': Result.objects.aggregate(avg=Avg('marks_obtained'))['avg'] or 0,
            }
        )
        return context


class StudentListView(StaffRequiredMixin, ListView):
    model = Student


class StudentCreateView(StaffRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')


class StudentUpdateView(StaffRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')


class StudentDeleteView(StaffRequiredMixin, DeleteView):
    model = Student
    success_url = reverse_lazy('student_list')


class TeacherListView(StaffRequiredMixin, ListView):
    model = Teacher


class TeacherCreateView(StaffRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    success_url = reverse_lazy('teacher_list')


class TeacherUpdateView(StaffRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    success_url = reverse_lazy('teacher_list')


class TeacherDeleteView(StaffRequiredMixin, DeleteView):
    model = Teacher
    success_url = reverse_lazy('teacher_list')


class SchoolClassListView(StaffRequiredMixin, ListView):
    model = SchoolClass


class SchoolClassCreateView(StaffRequiredMixin, CreateView):
    model = SchoolClass
    form_class = SchoolClassForm
    success_url = reverse_lazy('class_list')


class SchoolClassUpdateView(StaffRequiredMixin, UpdateView):
    model = SchoolClass
    form_class = SchoolClassForm
    success_url = reverse_lazy('class_list')


class SchoolClassDeleteView(StaffRequiredMixin, DeleteView):
    model = SchoolClass
    success_url = reverse_lazy('class_list')


class SubjectListView(StaffRequiredMixin, ListView):
    model = Subject


class SubjectCreateView(StaffRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    success_url = reverse_lazy('subject_list')


class SubjectUpdateView(StaffRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    success_url = reverse_lazy('subject_list')


class SubjectDeleteView(StaffRequiredMixin, DeleteView):
    model = Subject
    success_url = reverse_lazy('subject_list')


class AttendanceListView(StaffRequiredMixin, ListView):
    model = Attendance


class AttendanceCreateView(StaffRequiredMixin, CreateView):
    model = Attendance
    form_class = AttendanceForm
    success_url = reverse_lazy('attendance_list')


class AttendanceUpdateView(StaffRequiredMixin, UpdateView):
    model = Attendance
    form_class = AttendanceForm
    success_url = reverse_lazy('attendance_list')


class AttendanceDeleteView(StaffRequiredMixin, DeleteView):
    model = Attendance
    success_url = reverse_lazy('attendance_list')


class ResultListView(StaffRequiredMixin, ListView):
    model = Result


class ResultCreateView(StaffRequiredMixin, CreateView):
    model = Result
    form_class = ResultForm
    success_url = reverse_lazy('result_list')


class ResultUpdateView(StaffRequiredMixin, UpdateView):
    model = Result
    form_class = ResultForm
    success_url = reverse_lazy('result_list')


class ResultDeleteView(StaffRequiredMixin, DeleteView):
    model = Result
    success_url = reverse_lazy('result_list')


class ReportCardView(StaffRequiredMixin, TemplateView):
    template_name = 'results/report_card.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = get_object_or_404(Student, pk=self.kwargs['student_id'])
        results = Result.objects.filter(student=student).select_related('subject')
        context['student'] = student
        context['results'] = results
        context['overall_percentage'] = (
            sum(result.percentage for result in results) / len(results) if results else 0
        )
        return context
