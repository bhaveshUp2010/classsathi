import React from 'react';
import { Link } from 'react-router-dom';
import { BookOpen, FileText, Users, CheckCircle, Database, Plus, ArrowUpRight } from 'lucide-react';

export default function OverviewPage() {
  return (
    <div className="space-y-8">
      {/* Welcome Banner */}
      <div className="bg-gradient-to-r from-blue-600 to-indigo-700 rounded-2xl p-8 text-white shadow-lg shadow-blue-500/10">
        <h1 className="text-3xl font-bold tracking-tight">Welcome back, Demo Tutor 👋</h1>
        <p className="mt-2 text-blue-100 max-w-2xl text-sm leading-relaxed">
          ClassSaathi is ready to assist you. Prepare personalized lesson plans, evaluate student answers, or create tailored practice sets.
        </p>
      </div>

      {/* Quick Actions */}
      <div>
        <h2 className="text-lg font-bold text-slate-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <Link
            to="/dashboard/lesson-planner"
            className="p-5 bg-white border border-slate-200 rounded-2xl hover:border-blue-500/50 hover:shadow-md transition-all group flex flex-col justify-between"
          >
            <div className="flex items-center justify-between">
              <div className="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center font-semibold">
                <BookOpen className="w-5 h-5" />
              </div>
              <ArrowUpRight className="w-4 h-4 text-slate-400 group-hover:text-blue-600 transition-colors" />
            </div>
            <div className="mt-4">
              <h3 className="font-bold text-slate-900 group-hover:text-blue-600 transition-colors">Create Lesson Plan</h3>
              <p className="text-xs text-slate-500 mt-1">Generate AI-guided structured plans</p>
            </div>
          </Link>

          <Link
            to="/dashboard/assessments"
            className="p-5 bg-white border border-slate-200 rounded-2xl hover:border-blue-500/50 hover:shadow-md transition-all group flex flex-col justify-between"
          >
            <div className="flex items-center justify-between">
              <div className="w-10 h-10 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center font-semibold">
                <FileText className="w-5 h-5" />
              </div>
              <ArrowUpRight className="w-4 h-4 text-slate-400 group-hover:text-indigo-600 transition-colors" />
            </div>
            <div className="mt-4">
              <h3 className="font-bold text-slate-900 group-hover:text-indigo-600 transition-colors">Generate Assessment</h3>
              <p className="text-xs text-slate-500 mt-1">Quizzes and test papers</p>
            </div>
          </Link>

          <Link
            to="/dashboard/evaluation"
            className="p-5 bg-white border border-slate-200 rounded-2xl hover:border-blue-500/50 hover:shadow-md transition-all group flex flex-col justify-between"
          >
            <div className="flex items-center justify-between">
              <div className="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center font-semibold">
                <CheckCircle className="w-5 h-5" />
              </div>
              <ArrowUpRight className="w-4 h-4 text-slate-400 group-hover:text-emerald-600 transition-colors" />
            </div>
            <div className="mt-4">
              <h3 className="font-bold text-slate-900 group-hover:text-emerald-600 transition-colors">Evaluate Answer</h3>
              <p className="text-xs text-slate-500 mt-1">Rubric-based standard checks</p>
            </div>
          </Link>

          <Link
            to="/dashboard/knowledge-base"
            className="p-5 bg-white border border-slate-200 rounded-2xl hover:border-blue-500/50 hover:shadow-md transition-all group flex flex-col justify-between"
          >
            <div className="flex items-center justify-between">
              <div className="w-10 h-10 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center font-semibold">
                <Database className="w-5 h-5" />
              </div>
              <ArrowUpRight className="w-4 h-4 text-slate-400 group-hover:text-amber-600 transition-colors" />
            </div>
            <div className="mt-4">
              <h3 className="font-bold text-slate-900 group-hover:text-amber-600 transition-colors">Knowledge Base</h3>
              <p className="text-xs text-slate-500 mt-1">Manage documents & RAG scope</p>
            </div>
          </Link>
        </div>
      </div>

      {/* Teaching Activity Stats */}
      <div>
        <h2 className="text-lg font-bold text-slate-900 mb-4">Teaching Activity Overview</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Lesson Plans Created</p>
            <p className="text-3xl font-extrabold text-slate-900 mt-2">14</p>
            <div className="mt-4 flex items-center text-xs text-emerald-600 font-medium">
              <span>+3 this week</span>
            </div>
          </div>

          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Assessments Generated</p>
            <p className="text-3xl font-extrabold text-slate-900 mt-2">8</p>
            <div className="mt-4 flex items-center text-xs text-emerald-600 font-medium">
              <span>+2 this week</span>
            </div>
          </div>

          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Evaluated Answers</p>
            <p className="text-3xl font-extrabold text-slate-900 mt-2">32</p>
            <div className="mt-4 flex items-center text-xs text-emerald-600 font-medium">
              <span>+12 this week</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
