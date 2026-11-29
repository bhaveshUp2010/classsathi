import React from 'react';
import { Link } from 'react-router-dom';
import { BookOpen, Users, Award, Sparkles, CheckCircle2, ArrowRight, Globe, Shield, Zap } from 'lucide-react';

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 flex flex-col font-sans">
      {/* Navbar */}
      <header className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 rounded-xl bg-blue-600 flex items-center justify-center text-white font-bold text-xl shadow-md shadow-blue-500/20">
              CS
            </div>
            <span className="text-xl font-bold tracking-tight text-slate-900">ClassSaathi</span>
          </div>
          <nav className="hidden md:flex items-center space-x-8 text-sm font-medium text-slate-600">
            <a href="#features" className="hover:text-blue-600 transition-colors">Features</a>
            <a href="#how-it-works" className="hover:text-blue-600 transition-colors">How It Works</a>
            <a href="#benefits" className="hover:text-blue-600 transition-colors">Benefits</a>
          </nav>
          <div className="flex items-center space-x-4">
            <Link to="/login" className="text-sm font-semibold text-slate-700 hover:text-blue-600 px-4 py-2 transition-colors">
              Log in
            </Link>
            <Link to="/register" className="text-sm font-semibold text-white bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded-lg shadow-sm transition-all shadow-blue-500/20">
              Get Started
            </Link>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative pt-20 pb-24 lg:pt-32 lg:pb-36 bg-gradient-to-b from-white to-slate-50 overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 text-center">
          <div className="inline-flex items-center space-x-2 bg-blue-50 border border-blue-200/60 rounded-full px-4 py-1.5 text-xs font-semibold text-blue-700 mb-6 shadow-sm">
            <Sparkles className="w-3.5 h-3.5 text-blue-600" />
            <span>Agentic Multilingual AI Teaching Assistant</span>
          </div>
          <h1 className="text-4xl sm:text-6xl font-extrabold text-slate-900 tracking-tight max-w-4xl mx-auto leading-tight">
            Supercharge your tutoring with <span className="text-blue-600">AI intelligence</span>
          </h1>
          <p className="mt-6 text-lg sm:text-xl text-slate-600 max-w-2xl mx-auto leading-relaxed">
            Empower independent tutors with instant lesson planning, automated assessments, localized student practice, and rigorous answer evaluation.
          </p>
          <div className="mt-10 flex flex-col sm:flex-row justify-center items-center space-y-4 sm:space-y-0 sm:space-x-4">
            <Link to="/register" className="w-full sm:w-auto inline-flex items-center justify-center space-x-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold px-8 py-3.5 rounded-xl shadow-lg shadow-blue-500/25 transition-all text-base">
              <span>Start Free Trial</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
            <Link to="/dashboard" className="w-full sm:w-auto inline-flex items-center justify-center space-x-2 bg-white hover:bg-slate-100 text-slate-700 font-semibold px-8 py-3.5 rounded-xl border border-slate-200 shadow-sm transition-all text-base">
              <span>Explore Dashboard</span>
            </Link>
          </div>
        </div>
      </section>

      {/* Features */}
      <section id="features" className="py-20 bg-white border-t border-slate-200/60">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-3xl mx-auto">
            <h2 className="text-xs font-bold text-blue-600 uppercase tracking-wider">Powerful Capabilities</h2>
            <h3 className="mt-2 text-3xl font-bold text-slate-900">Everything a modern tutor needs</h3>
            <p className="mt-4 text-slate-600">Designed specifically to reduce prep time and elevate student engagement.</p>
          </div>
          <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="p-8 rounded-2xl bg-slate-50 border border-slate-200/80 hover:border-blue-500/40 transition-all shadow-sm group">
              <div className="w-12 h-12 rounded-xl bg-blue-600/10 text-blue-600 flex items-center justify-center font-bold mb-6 group-hover:scale-110 transition-transform">
                <BookOpen className="w-6 h-6" />
              </div>
              <h4 className="text-xl font-bold text-slate-900">AI Lesson Planner</h4>
              <p className="mt-3 text-slate-600 text-sm leading-relaxed">
                Generate tailored, curriculum-aligned lesson plans with structured durations, pedagogical tips, and interactive activities in seconds.
              </p>
            </div>
            <div className="p-8 rounded-2xl bg-slate-50 border border-slate-200/80 hover:border-blue-500/40 transition-all shadow-sm group">
              <div className="w-12 h-12 rounded-xl bg-blue-600/10 text-blue-600 flex items-center justify-center font-bold mb-6 group-hover:scale-110 transition-transform">
                <Award className="w-6 h-6" />
              </div>
              <h4 className="text-xl font-bold text-slate-900">Automated Assessments</h4>
              <p className="mt-3 text-slate-600 text-sm leading-relaxed">
                Create comprehensive quizzes and tests with adjustable difficulty levels, clear answer keys, and curriculum mapping.
              </p>
            </div>
            <div className="p-8 rounded-2xl bg-slate-50 border border-slate-200/80 hover:border-blue-500/40 transition-all shadow-sm group">
              <div className="w-12 h-12 rounded-xl bg-blue-600/10 text-blue-600 flex items-center justify-center font-bold mb-6 group-hover:scale-110 transition-transform">
                <Users className="w-6 h-6" />
              </div>
              <h4 className="text-xl font-bold text-slate-900">Answer Evaluation</h4>
              <p className="mt-3 text-slate-600 text-sm leading-relaxed">
                Evaluate student answers against official standards with detailed rubrics, constructive feedback, and targeted weakness analysis.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="py-20 bg-slate-50 border-t border-slate-200/60">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-3xl mx-auto">
            <h2 className="text-xs font-bold text-blue-600 uppercase tracking-wider">Simple Workflow</h2>
            <h3 className="mt-2 text-3xl font-bold text-slate-900">How ClassSaathi works for you</h3>
          </div>
          <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="bg-white p-8 rounded-2xl border border-slate-200 shadow-sm relative">
              <span className="absolute top-4 right-4 text-4xl font-black text-slate-100">01</span>
              <h4 className="text-lg font-bold text-slate-900 mb-2">Upload Curriculum</h4>
              <p className="text-slate-600 text-sm">Upload textbooks, notes, or syllabus PDFs into the RAG Knowledge Base.</p>
            </div>
            <div className="bg-white p-8 rounded-2xl border border-slate-200 shadow-sm relative">
              <span className="absolute top-4 right-4 text-4xl font-black text-slate-100">02</span>
              <h4 className="text-lg font-bold text-slate-900 mb-2">Generate & Plan</h4>
              <p className="text-slate-600 text-sm">Use AI agents to instantly build lesson plans, quizzes, and targeted practice sets.</p>
            </div>
            <div className="bg-white p-8 rounded-2xl border border-slate-200 shadow-sm relative">
              <span className="absolute top-4 right-4 text-4xl font-black text-slate-100">03</span>
              <h4 className="text-lg font-bold text-slate-900 mb-2">Teach & Evaluate</h4>
              <p className="text-slate-600 text-sm">Deliver high-impact tutoring and evaluate student submissions with automated feedback.</p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Footer Section */}
      <footer className="bg-slate-900 text-white py-12 border-t border-slate-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between">
          <div className="flex items-center space-x-3 mb-6 md:mb-0">
            <div className="w-8 h-8 rounded-lg bg-blue-600 flex items-center justify-center text-white font-bold text-lg">
              CS
            </div>
            <span className="text-lg font-bold tracking-tight">ClassSaathi</span>
          </div>
          <p className="text-slate-400 text-sm mb-6 md:mb-0">
            © 2026 ClassSaathi. All rights reserved. Agentic Multilingual AI Teaching Assistant.
          </p>
          <div className="flex space-x-6 text-sm text-slate-400">
            <a href="#" className="hover:text-white transition-colors">Privacy</a>
            <a href="#" className="hover:text-white transition-colors">Terms</a>
            <a href="#" className="hover:text-white transition-colors">Contact</a>
          </div>
        </div>
      </footer>
    </div>
  );
}
