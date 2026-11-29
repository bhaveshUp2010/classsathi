import React from 'react';
import { Settings, User, Bell, Shield } from 'lucide-react';

export default function SettingsPage() {
  return (
    <div className="space-y-6 max-w-4xl">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Tutor Settings</h1>
        <p className="text-slate-500 text-sm mt-1">Manage your profile, preferences, and API configuration</p>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200 shadow-sm divide-y divide-slate-100">
        <div className="p-6">
          <h2 className="text-lg font-bold text-slate-900 mb-4 flex items-center space-x-2">
            <User className="w-5 h-5 text-blue-600" />
            <span>Profile Information</span>
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">Full Name</label>
              <input
                type="text"
                defaultValue="Demo Tutor"
                className="w-full px-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-sm"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">Email Address</label>
              <input
                type="email"
                defaultValue="tutor@classsaathi.com"
                className="w-full px-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-sm"
              />
            </div>
          </div>
        </div>

        <div className="p-6">
          <h2 className="text-lg font-bold text-slate-900 mb-4 flex items-center space-x-2">
            <Bell className="w-5 h-5 text-blue-600" />
            <span>Notification Preferences</span>
          </h2>
          <div className="space-y-3">
            <label className="flex items-center space-x-3 text-sm text-slate-700">
              <input type="checkbox" defaultChecked className="rounded border-slate-300 text-blue-600 focus:ring-blue-600 w-4 h-4" />
              <span>Email notifications for student assessment completions</span>
            </label>
            <label className="flex items-center space-x-3 text-sm text-slate-700">
              <input type="checkbox" defaultChecked className="rounded border-slate-300 text-blue-600 focus:ring-blue-600 w-4 h-4" />
              <span>Weekly teaching activity summary report</span>
            </label>
          </div>
        </div>

        <div className="p-6">
          <h2 className="text-lg font-bold text-slate-900 mb-4 flex items-center space-x-2">
            <Shield className="w-5 h-5 text-blue-600" />
            <span>AI Model & RAG Configuration</span>
          </h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">Default AI Model</label>
              <select className="w-full px-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-sm">
                <option>Google Gemini / Claude Agent</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">Retrieval Top-K Chunks</label>
              <input type="number" defaultValue="5" className="w-full px-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-sm" />
            </div>
          </div>
        </div>

        <div className="p-6 flex justify-end">
          <button className="bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold px-6 py-2.5 rounded-xl shadow-md shadow-blue-500/20 transition-all">
            Save Changes
          </button>
        </div>
      </div>
    </div>
  );
}
