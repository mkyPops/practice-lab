// network-stub.ts
// A lightweight helper for Playwright tests that intercepts network requests
// matching a URL pattern, serves canned fixture responses, and records call
// metadata so tests can assert on invocation count and request payloads.

import type { Page, Route, Request } from '@playwright/test';

export interface StubOptions {
  status?: number;
  contentType?: string;
  body?: unknown;
}

interface RecordedCall {
  url: string;
  method: string;
  postData: unknown;
}

export class ApiStub {
  private calls: RecordedCall[] = [];

  private constructor(private readonly page: Page, private readonly pattern: string | RegExp) {}

  /** Installs a route handler that returns `options.body` for every matching request. */
  static async install(page: Page, pattern: string | RegExp, options: StubOptions = {}): Promise<ApiStub> {
    const stub = new ApiStub(page, pattern);
    await page.route(pattern, (route: Route, request: Request) => stub.handle(route, request, options));
    return stub;
  }

  private async handle(route: Route, request: Request, options: StubOptions): Promise<void> {
    // Record the call before fulfilling so assertions can inspect payloads even on failure.
    let postData: unknown;
    try {
      postData = request.postDataJSON();
    } catch {
      postData = request.postData();
    }
    this.calls.push({ url: request.url(), method: request.method(), postData });

    await route.fulfill({
      status: options.status ?? 200,
      contentType: options.contentType ?? 'application/json',
      body: typeof options.body === 'string' ? options.body : JSON.stringify(options.body ?? {}),
    });
  }

  /** Removes the route handler; call in test teardown. */
  async dispose(): Promise<void> {
    await this.page.unroute(this.pattern);
  }

  getCallCount(): number {
    return this.calls.length;
  }

  getCalls(): ReadonlyArray<RecordedCall> {
    return this.calls;
  }

  /** Asserts exactly `count` requests were intercepted. */
  assertCallCount(count: number): void {
    if (this.calls.length !== count) {
      throw new Error(`Expected ${count} call(s) to ${this.pattern}, got ${this.calls.length}`);
    }
  }

  /** Asserts at least one recorded call deep-matches the given payload. */
  assertCalledWith(expectedPayload: unknown): void {
    const match = this.calls.some(
      (call) => JSON.stringify(call.postData) === JSON.stringify(expectedPayload)
    );
    if (!match) {
      throw new Error(
        `No call to ${this.pattern} matched payload ${JSON.stringify(expectedPayload)}. ` +
          `Recorded payloads: ${JSON.stringify(this.calls.map((c) => c.postData))}`
      );
    }
  }
}
