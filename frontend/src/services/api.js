import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
});

export const DEMO_IDS = {
  tutor_id: '00000000-0000-0000-0000-000000000001',
  subject_id: '00000000-0000-0000-0000-000000000002',
  topic_id: '00000000-0000-0000-0000-000000000003',
};

export const RAGService = {
  generateLessonPlan: (data) => api.post('/rag/agent/lesson-plan', { ...DEMO_IDS, ...data }),
  generateAssessment: (data) => api.post('/rag/agent/assessment', { ...DEMO_IDS, ...data }),
  evaluateAnswer: (data) => api.post('/rag/agent/evaluate', { ...DEMO_IDS, ...data }),
  generatePractice: (data) => api.post('/rag/agent/practice', { ...DEMO_IDS, ...data }),
  generalQuery: (data) => api.post('/rag/agent/query', { ...DEMO_IDS, ...data }),

  // Knowledge Base Documents
  listDocuments: (tutorId = DEMO_IDS.tutor_id) => api.get(`/rag/documents?tutor_id=${tutorId}`),
  ingestDocument: (data) => api.post('/rag/ingest', { tutor_id: DEMO_IDS.tutor_id, ...data }),
  deleteDocument: (documentId, tutorId = DEMO_IDS.tutor_id) => api.delete(`/rag/documents/${documentId}?tutor_id=${tutorId}`),
};

export default api;
