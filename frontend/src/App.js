import React, { useState, useEffect } from 'react';
import './App.css';
import axios from 'axios';
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card';
import { Button } from './components/ui/button';
import { Input } from './components/ui/input';
import { Badge } from './components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/tabs';
import { Separator } from './components/ui/separator';
import { ScrollArea } from './components/ui/scroll-area';
import { Search, BarChart3, Building2, BrainCircuit } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState(null);
  const [comparison, setComparison] = useState(null);
  const [compareCriteria, setCompareCriteria] = useState('');

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const result = await axios.get(`${API}/stats`);
      setStats(result.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const handleQuery = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    try {
      const result = await axios.post(`${API}/query`, {
        query: query.trim(),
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

  const handleComparison = async (e) => {
    e.preventDefault();
    if (!compareCriteria.trim()) return;

    setLoading(true);
    try {
      const result = await axios.post(`${API}/compare`, {
        criteria: compareCriteria.trim()
      });
      setComparison(result.data);
    } catch (error) {
      console.error('Error processing comparison:', error);
      setComparison({ error: 'Failed to process comparison. Please try again.' });
    } finally {
      setLoading(false);
    }
  };

  const handleScrape = async () => {
    setLoading(true);
    try {
      await axios.post(`${API}/scrape`);
      await fetchStats();
      alert('Websites scraped successfully!');
    } catch (error) {
      console.error('Error scraping websites:', error);
      alert('Failed to scrape websites. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const sampleQueries = [
    "What is Workeen AI and what are its key features?",
    "How does QRPatrol work for security management?",
    "What services does Terracom SA provide?",
    "Compare the target markets of Workeen AI and QRPatrol",
    "What are the benefits of using AI-powered scheduling?"
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center gap-3 mb-4">
            <BrainCircuit className="h-12 w-12 text-blue-600" />
            <h1 className="text-4xl font-bold text-slate-800">RAG Assistant</h1>
          </div>
          <p className="text-xl text-slate-600 max-w-2xl mx-auto">
            Enterprise-level AI assistant for Terracom SA, Workeen.ai, and QRPatrol
          </p>
          <div className="flex items-center justify-center gap-4 mt-4">
            <Badge variant="outline" className="flex items-center gap-1">
              <Building2 className="h-3 w-3" />
              Terracom SA
            </Badge>
            <Badge variant="outline">Workeen.ai</Badge>
            <Badge variant="outline">QRPatrol</Badge>
          </div>
        </div>

        {/* Stats */}
        {stats && (
          <Card className="mb-8">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <BarChart3 className="h-5 w-5" />
                System Statistics
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="text-center">
                  <div className="text-2xl font-bold text-blue-600">{stats.scraped_websites}</div>
                  <div className="text-sm text-slate-600">Websites Scraped</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-green-600">{stats.total_queries}</div>
                  <div className="text-sm text-slate-600">Total Queries</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-purple-600">{stats.vector_index_size}</div>
                  <div className="text-sm text-slate-600">Vector Index Size</div>
                </div>
                <div className="text-center">
                  <Button onClick={handleScrape} disabled={loading} size="sm">
                    {loading ? 'Scraping...' : 'Refresh Data'}
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Main Interface */}
        <Tabs defaultValue="query" className="w-full">
          <TabsList className="grid w-full grid-cols-2 mb-8">
            <TabsTrigger value="query">Ask Questions</TabsTrigger>
            <TabsTrigger value="compare">Compare Companies</TabsTrigger>
          </TabsList>

          <TabsContent value="query" className="space-y-6">
            {/* Query Form */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Search className="h-5 w-5" />
                  Ask About Companies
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

                {/* Sample Queries */}
                <div className="mt-6">
                  <h3 className="text-sm font-medium text-slate-700 mb-3">Sample Questions:</h3>
                  <div className="grid gap-2">
                    {sampleQueries.map((sample, index) => (
                      <Button
                        key={index}
                        variant="ghost"
                        className="text-left justify-start h-auto p-3 text-sm"
                        onClick={() => setQuery(sample)}
                      >
                        "{sample}"
                      </Button>
                    ))}
                  </div>
                </div>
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
          </TabsContent>

          <TabsContent value="compare" className="space-y-6">
            {/* Comparison Form */}
            <Card>
              <CardHeader>
                <CardTitle>Compare Companies</CardTitle>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleComparison} className="space-y-4">
                  <Input
                    type="text"
                    placeholder="Enter comparison criteria (e.g., 'services offered', 'target market')"
                    value={compareCriteria}
                    onChange={(e) => setCompareCriteria(e.target.value)}
                    className="text-lg"
                  />
                  <Button type="submit" disabled={loading || !compareCriteria.trim()} className="w-full">
                    {loading ? 'Comparing...' : 'Compare Companies'}
                  </Button>
                </form>
              </CardContent>
            </Card>

            {/* Comparison Response */}
            {comparison && (
              <Card>
                <CardHeader>
                  <CardTitle>Comparison Results</CardTitle>
                </CardHeader>
                <CardContent>
                  {comparison.error ? (
                    <div className="text-red-600">{comparison.error}</div>
                  ) : (
                    <div className="space-y-4">
                      <div className="flex items-center gap-2 mb-4">
                        <Badge>{comparison.criteria}</Badge>
                        <span className="text-sm text-slate-500">
                          Based on {comparison.sources_used} sources
                        </span>
                      </div>
                      <div className="bg-slate-50 rounded-lg p-4">
                        <p className="text-slate-800 leading-relaxed whitespace-pre-wrap">
                          {comparison.comparison}
                        </p>
                      </div>
                    </div>
                  )}
                </CardContent>
              </Card>
            )}
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}

export default App;