import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import './index.css'

// Placeholder Pages
import LandingPage from './pages/LandingPage'
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import DashboardLayout from './pages/dashboard/DashboardLayout'
import OverviewPage from './pages/dashboard/OverviewPage'
import LessonPlannerPage from './pages/dashboard/LessonPlannerPage'
import AssessmentsPage from './pages/dashboard/AssessmentsPage'
import StudentPracticePage from './pages/dashboard/StudentPracticePage'
import AnswerEvaluationPage from './pages/dashboard/AnswerEvaluationPage'
import KnowledgeBasePage from './pages/dashboard/KnowledgeBasePage'
import SettingsPage from './pages/dashboard/SettingsPage'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />

        <Route path="/dashboard" element={<DashboardLayout />}>
          <Route index element={<OverviewPage />} />
          <Route path="lesson-planner" element={<LessonPlannerPage />} />
          <Route path="assessments" element={<AssessmentsPage />} />
          <Route path="practice" element={<StudentPracticePage />} />
          <Route path="evaluation" element={<AnswerEvaluationPage />} />
          <Route path="knowledge-base" element={<KnowledgeBasePage />} />
          <Route path="settings" element={<SettingsPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </React.StrictMode>,
)
