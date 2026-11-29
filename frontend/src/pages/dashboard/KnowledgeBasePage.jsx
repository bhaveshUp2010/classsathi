import React, { useState, useEffect } from 'react';
import { RAGService, DEMO_IDS } from '../../services/api';
import { Database, Plus, Trash2, Loader2, AlertCircle, FileText, CheckCircle2 } from 'lucide-react';

export default function KnowledgeBasePage() {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Ingestion form state
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [ingesting, setIngesting] = useState(false);
  const [ingestError, setIngestError] = useState(null);
  const [successMessage, setSuccessMessage] = useState(null);

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const res = await RAGService.listDocuments();
      setDocuments(res.data.documents || []);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to fetch knowledge base documents.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  const handleIngest = async (e) => {
    e.preventDefault();
    if (!title || !content) return;
    setIngesting(true);
    setIngestError(null);
    setSuccessMessage(null);

    try {
      await RAGService.ingestDocument({
        title,
        content,
        subject_id: DEMO_IDS.subject_id,
        topic_id: DEMO_IDS.topic_id,
      });
      setSuccessMessage('Document ingested and embedded successfully!');
      setTitle('');
      setContent('');
      fetchDocuments();
    } catch (err) {
      setIngestError(err.response?.data?.detail || 'Failed to ingest document.');
    } finally {
      setIngesting(false);
    }
  };

  const handleDelete = async (docId) => {
    if (!window.confirm('Are you sure you want to delete this document?')) return;
    try {
      await RAGService.deleteDocument(docId);
      fetchDocuments();
    } catch (err) {
      alert(err.response?.data?.detail || 'Failed to delete document.');
    }
  };

  return (
    <div className="space-y-8 max-w-5xl">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 tracking-tight">RAG Knowledge Base</h1>
        <p className="text-slate-500 text-sm mt-1">Upload curriculum documents, textbooks, and notes for AI grounding</p>
      </div>

      {/* Ingest Form */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
        <h2 className="text-lg font-bold text-slate-900 mb-4 flex items-center space-x-2">
          <Plus className="w-5 h-5 text-blue-600" />
          <span>Ingest New Document</span>
        </h2>

        {ingestError && (
          <div className="mb-4 bg-red-50 border border-red-200 text-red-700 p-3 rounded-xl text-sm flex items-center space-x-2">
            <AlertCircle className="w-4 h-4 text-red-600 flex-shrink-0" />
            <span>{ingestError}</span>
          </div>
        )}

        {successMessage && (
          <div className="mb-4 bg-emerald-50 border border-emerald-200 text-emerald-700 p-3 rounded-xl text-sm flex items-center space-x-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-600 flex-shrink-0" />
            <span>{successMessage}</span>
          </div>
        )}

        <form onSubmit={handleIngest} className="space-y-4">
          <div>
            <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">
              Document Title
            </label>
            <input
              type="text"
              required
              placeholder="e.g. NCERT Grade 8 Science Chapter 1"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-blue-600 focus:bg-white"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1">
              Document Content / Text
            </label>
            <textarea
              required
              rows="5"
              placeholder="Paste curriculum text or chapter content here..."
              value={content}
              onChange={(e) => setContent(e.target.value)}
              className="w-full px-4 py-2.5 bg-slate-50 border border-slate-200 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-blue-600 focus:bg-white"
            />
          </div>

          <div className="flex justify-end">
            <button
              type="submit"
              disabled={ingesting}
              className="inline-flex items-center space-x-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold px-6 py-2.5 rounded-xl shadow-md shadow-blue-500/20 transition-all disabled:opacity-50"
            >
              {ingesting ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span>Ingesting & Embedding...</span>
                </>
              ) : (
                <>
                  <Plus className="w-4 h-4" />
                  <span>Ingest Document</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>

      {/* Document List */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-lg font-bold text-slate-900">Ingested Documents</h2>

        {loading ? (
          <div className="flex justify-center py-12">
            <Loader2 className="w-6 h-6 animate-spin text-blue-600" />
          </div>
        ) : error ? (
          <div className="text-red-600 text-sm">{error}</div>
        ) : documents.length === 0 ? (
          <p className="text-slate-500 text-sm py-8 text-center">No documents ingested yet. Add one above.</p>
        ) : (
          <div className="divide-y divide-slate-100">
            {documents.map((doc) => (
              <div key={doc.id} className="py-4 flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
                    <FileText className="w-5 h-5" />
                  </div>
                  <div>
                    <h3 className="font-bold text-slate-900 text-sm">{doc.title}</h3>
                    <p className="text-xs text-slate-500 mt-0.5">
                      Status: <span className="font-semibold uppercase text-emerald-600">{doc.status}</span> • Chunks: {doc.chunk_count}
                    </p>
                  </div>
                </div>
                <button
                  onClick={() => handleDelete(doc.id)}
                  className="p-2 text-slate-400 hover:text-red-600 rounded-lg hover:bg-red-50 transition-colors"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
