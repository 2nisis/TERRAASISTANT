import React, { useState, useEffect } from 'react';
import './App.css';
import axios from 'axios';
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card';
import { Button } from './components/ui/button';
import { Input } from './components/ui/input';
import { Badge } from './components/ui/badge';
import { Separator } from './components/ui/separator';
import { ScrollArea } from './components/ui/scroll-area';
import { Search, Building2, BrainCircuit } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [selectedCompany, setSelectedCompany] = useState('');

  const handleQuery = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    try {
      // Add company context to the query if a company is selected
      let contextualQuery = query.trim();
      if (selectedCompany) {
        contextualQuery = `${query.trim()} on ${selectedCompany}`;
      }
      
      const result = await axios.post(`${API}/query`, {
        query: contextualQuery,
        max_results: 5
      });
      setResponse(result.data);
    } catch (error) {
      console.error('Error processing query:', error);
      setResponse({ error: 'Failed to process query. Please try again.' });
    } finally {
      setLoading(false);
    }
  };

  const handleCompanySelect = (company) => {
    setSelectedCompany(selectedCompany === company ? '' : company);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center gap-3 mb-4">
            <BrainCircuit className="h-12 w-12 text-blue-600" />
            <h1 className="text-4xl font-bold text-slate-800">TERRACOM ASSISTANT</h1>
          </div>
          <p className="text-xl text-slate-600 max-w-2xl mx-auto">
            AI assistant for Terracom SA
          </p>
          <div className="flex items-center justify-center gap-4 mt-4">
            <Badge 
              variant={selectedCompany === 'Terracom' ? "default" : "outline"} 
              className={`flex items-center gap-1 cursor-pointer transition-colors ${
                selectedCompany === 'Terracom' ? 'bg-blue-600 text-white' : 'hover:bg-slate-100'
              }`}
              onClick={() => handleCompanySelect('Terracom')}
            >
              <Building2 className="h-3 w-3" />
              Terracom SA
            </Badge>
            <Badge 
              variant={selectedCompany === 'Workeen' ? "default" : "outline"}
              className={`cursor-pointer transition-colors ${
                selectedCompany === 'Workeen' ? 'bg-blue-600 text-white' : 'hover:bg-slate-100'
              }`}
              onClick={() => handleCompanySelect('Workeen')}
            >
              Workeen.ai
            </Badge>
            <Badge 
              variant={selectedCompany === 'QRPatrol' ? "default" : "outline"}
              className={`cursor-pointer transition-colors ${
                selectedCompany === 'QRPatrol' ? 'bg-blue-600 text-white' : 'hover:bg-slate-100'
              }`}
              onClick={() => handleCompanySelect('QRPatrol')}
            >
              QRPatrol
            </Badge>
          </div>
          {selectedCompany && (
            <div className="text-sm text-slate-500 mt-2">
              Context selected: {selectedCompany} - Your queries will include "{selectedCompany}" context
            </div>
          )}
        </div>

        {/* Main Interface */}
        <div className="w-full max-w-4xl mx-auto space-y-6">
          {/* Query Form */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Search className="h-5 w-5" />
                Ask About Workeen / QRPatrol
              </CardTitle>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleQuery} className="space-y-4">
                <Input
                  type="text"
                  placeholder="Ask anything about Terracom SA, Workeen.ai, or QRPatrol..."
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  className="text-lg"
                />
                <Button type="submit" disabled={loading || !query.trim()} className="w-full">
                  {loading ? 'Processing...' : 'Ask Question'}
                </Button>
              </form>
            </CardContent>
          </Card>

          {/* Query Response */}
          {response && (
            <Card>
              <CardHeader>
                <CardTitle>Response</CardTitle>
              </CardHeader>
              <CardContent>
                {response.error ? (
                  <div className="text-red-600">{response.error}</div>
                ) : (
                  <div className="space-y-6">
                    <div>
                      <h3 className="font-medium text-slate-700 mb-2">Answer:</h3>
                      <div className="bg-slate-50 rounded-lg p-4">
                        <p className="text-slate-800 leading-relaxed whitespace-pre-wrap">
                          {response.answer}
                        </p>
                      </div>
                    </div>

                    {response.sources && response.sources.length > 0 && (
                      <div>
                        <h3 className="font-medium text-slate-700 mb-3">
                          Sources ({response.sources.length}):
                        </h3>
                        <div className="space-y-3">
                          {response.sources.map((source, index) => (
                            <div key={index} className="border rounded-lg p-4">
                              <div className="flex items-center justify-between mb-2">
                                <Badge variant="secondary">{source.company}</Badge>
                                <span className="text-sm text-slate-500">
                                  {(source.similarity * 100).toFixed(1)}% relevance
                                </span>
                              </div>
                              <h4 className="font-medium text-slate-700">{source.title}</h4>
                              <a
                                href={source.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="text-blue-600 hover:underline text-sm"
                              >
                                {source.url}
                              </a>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    {response.retrieved_chunks && response.retrieved_chunks.length > 0 && (
                      <div>
                        <h3 className="font-medium text-slate-700 mb-3">Retrieved Content:</h3>
                        <ScrollArea className="h-64 border rounded-lg p-4">
                          {response.retrieved_chunks.map((chunk, index) => (
                            <div key={index} className="mb-4 last:mb-0">
                              <Badge variant="outline" className="mb-2">Chunk {index + 1}</Badge>
                              <p className="text-sm text-slate-600">{chunk}</p>
                              {index < response.retrieved_chunks.length - 1 && (
                                <Separator className="my-4" />
                              )}
                            </div>
                          ))}
                        </ScrollArea>
                      </div>
                    )}
                  </div>
                )}
              </CardContent>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;