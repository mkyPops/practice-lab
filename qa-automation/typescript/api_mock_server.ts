// lightweight-mock-server.ts
//
// A minimal Express-based mock server for QA testing.
// It records every incoming request (method, path, headers, body, timestamp)
// and serves configurable fixture responses registered via a control API.
// Fixtures are keyed by "METHOD PATH" and can be set/cleared at runtime,
// making it easy to script different backend behaviors from test code.

import express, { Request, Response, NextFunction } from 'express';

interface Fixture {
  status: number;
  body: unknown;
  headers?: Record<string, string>;
}

interface RecordedRequest {
  method: string;
  path: string;
  headers: Record<string, unknown>;
  body: unknown;
  timestamp: string;
}

const app = express();
app.use(express.json());

const fixtures = new Map<string, Fixture>();
const requestLog: RecordedRequest[] = [];

const fixtureKey = (method: string, path: string) => `${method.toUpperCase()} ${path}`;

// --- Control API: register a fixture response ---
app.post('/__fixtures', (req: Request, res: Response) => {
  const { method, path, status = 200, body = {}, headers } = req.body ?? {};
  if (!method || !path) {
    return res.status(400).json({ error: 'method and path are required' });
  }
  fixtures.set(fixtureKey(method, path), { status, body, headers });
  res.status(201).json({ ok: true });
});

// --- Control API: inspect recorded requests ---
app.get('/__requests', (_req: Request, res: Response) => {
  res.json(requestLog);
});

// --- Control API: reset recorded requests and fixtures ---
app.delete('/__requests', (_req: Request, res: Response) => {
  requestLog.length = 0;
  res.status(204).send();
});

app.delete('/__fixtures', (_req: Request, res: Response) => {
  fixtures.clear();
  res.status(204).send();
});

// --- Catch-all: record every request, then serve a fixture if one matches ---
app.use((req: Request, res: Response, _next: NextFunction) => {
  requestLog.push({
    method: req.method,
    path: req.path,
    headers: req.headers,
    body: req.body,
    timestamp: new Date().toISOString(),
  });

  const fixture = fixtures.get(fixtureKey(req.method, req.path));
  if (!fixture) {
    return res.status(404).json({ error: `No fixture registered for ${req.method} ${req.path}` });
  }

  if (fixture.headers) {
    for (const [key, value] of Object.entries(fixture.headers)) {
      res.setHeader(key, value);
    }
  }
  res.status(fixture.status).json(fixture.body);
});

const PORT = process.env.MOCK_SERVER_PORT ? Number(process.env.MOCK_SERVER_PORT) : 4000;
app.listen(PORT, () => {
  console.log(`Mock server listening on port ${PORT}`);
});

export default app;
