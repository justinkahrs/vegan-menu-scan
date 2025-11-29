import React, { useState } from 'react';
import { Search, FileText, Check, AlertTriangle, XCircle, Loader2 } from 'lucide-react';

function App() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleAnalyze = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch('/api/analyze?url=' + encodeURIComponent(url), {
        method: 'POST',
      });
      if (!response.ok) {
        throw new Error('Analysis failed');
      }
      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 text-gray-900 font-sans">
      <header className="bg-green-700 text-white p-6 shadow-lg">
        <div className="max-w-4xl mx-auto flex items-center gap-3">
          <FileText className="w-8 h-8" />
          <h1 className="text-2xl font-bold">Vegan Menu Analyzer</h1>
        </div>
      </header>

      <main className="max-w-4xl mx-auto p-6">
        <div className="bg-white rounded-xl shadow-md p-8 mb-8">
          <h2 className="text-xl font-semibold mb-4">Analyze a Restaurant Menu</h2>
          <form onSubmit={handleAnalyze} className="flex gap-4">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-3 text-gray-400 w-5 h-5" />
              <input
                type="text"
                placeholder="Enter restaurant URL or PDF link..."
                className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent outline-none transition"
                value={url}
                onChange={(e) => setUrl(e.target.value)}
                required
              />
            </div>
            <button
              type="submit"
              disabled={loading}
              className="bg-green-600 hover:bg-green-700 text-white px-8 py-3 rounded-lg font-medium transition flex items-center gap-2 disabled:opacity-50"
            >
              {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : 'Analyze'}
            </button>
          </form>
          {error && (
            <div className="mt-4 p-4 bg-red-50 text-red-700 rounded-lg border border-red-200 flex items-center gap-2">
              <XCircle className="w-5 h-5" />
              {error}
            </div>
          )}
        </div>

        {result && (
          <div className="space-y-8">
            {/* Summary Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <SummaryCard label="Total Items" value={result.summary.total_items} color="bg-gray-100 text-gray-800" />
              <SummaryCard label="Vegan" value={result.summary.vegan_items} color="bg-green-100 text-green-800" />
              <SummaryCard label="Modifiable" value={result.summary.modifiable_items} color="bg-yellow-100 text-yellow-800" />
              <SummaryCard label="Not Vegan" value={result.summary.not_vegan_items} color="bg-red-100 text-red-800" />
            </div>

            {/* Menu Sections */}
            <div className="bg-white rounded-xl shadow-md overflow-hidden">
              <div className="p-6 border-b border-gray-100">
                <h3 className="text-lg font-semibold">Menu Analysis</h3>
                <p className="text-sm text-gray-500">{result.menu.restaurant_name}</p>
              </div>

              <div className="divide-y divide-gray-100">
                {result.menu.sections.map((section, idx) => (
                  <div key={idx} className="p-6">
                    <h4 className="text-md font-bold text-gray-700 mb-4 uppercase tracking-wide">{section.name}</h4>
                    <div className="space-y-4">
                      {section.items.map((item, i) => (
                        <MenuItemRow key={i} item={item} />
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

function SummaryCard({ label, value, color }) {
  return (
    <div className={`p-4 rounded-lg ${color} flex flex-col items-center justify-center`}>
      <span className="text-3xl font-bold">{value}</span>
      <span className="text-sm font-medium opacity-80">{label}</span>
    </div>
  );
}

function MenuItemRow({ item }) {
  const statusColors = {
    VEGAN: 'bg-green-100 text-green-800 border-green-200',
    MODIFIABLE: 'bg-yellow-100 text-yellow-800 border-yellow-200',
    NOT_VEGAN: 'bg-red-100 text-red-800 border-red-200',
    AMBIGUOUS: 'bg-gray-100 text-gray-800 border-gray-200',
  };

  const statusIcons = {
    VEGAN: <Check className="w-4 h-4" />,
    MODIFIABLE: <AlertTriangle className="w-4 h-4" />,
    NOT_VEGAN: <XCircle className="w-4 h-4" />,
    AMBIGUOUS: <AlertTriangle className="w-4 h-4" />,
  };

  return (
    <div className="flex items-start justify-between group">
      <div className="flex-1 pr-4">
        <div className="flex items-center gap-2 mb-1">
          <h5 className="font-medium text-gray-900">{item.name}</h5>
          <span className={`text-xs px-2 py-0.5 rounded-full border flex items-center gap-1 ${statusColors[item.vegan_status]}`}>
            {statusIcons[item.vegan_status]}
            {item.vegan_status}
          </span>
        </div>
        <p className="text-sm text-gray-600 mb-1">{item.description}</p>
        <p className="text-xs text-gray-500 italic">{item.explanation}</p>
        {item.modifications && item.modifications.length > 0 && (
          <div className="mt-2 text-xs bg-yellow-50 text-yellow-800 p-2 rounded border border-yellow-100">
            <strong>Tip:</strong> {item.modifications.join(', ')}
          </div>
        )}
      </div>
      {item.price && <span className="text-sm font-medium text-gray-500">{item.price}</span>}
    </div>
  );
}

export default App;
