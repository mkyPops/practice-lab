// custom-reporter.ts
// A custom Playwright reporter that collects test outcomes and emits a
// structured JSON summary (pass/fail counts + details for failed tests)
// once the full test run has completed.

import type {
  Reporter,
  FullConfig,
  Suite,
  TestCase,
  TestResult,
  FullResult,
} from '@playwright/test/reporter';
import * as fs from 'fs';
import * as path from 'path';

interface FailedTestDetail {
  title: string;
  file: string;
  error: string | undefined;
  duration: number;
}

interface Summary {
  totalTests: number;
  passed: number;
  failed: number;
  skipped: number;
  flaky: number;
  durationMs: number;
  failures: FailedTestDetail[];
}

class JsonSummaryReporter implements Reporter {
  private startTime = 0;
  private summary: Summary = {
    totalTests: 0,
    passed: 0,
    failed: 0,
    skipped: 0,
    flaky: 0,
    durationMs: 0,
    failures: [],
  };

  onBegin(_config: FullConfig, _suite: Suite): void {
    this.startTime = Date.now();
  }

  onTestEnd(test: TestCase, result: TestResult): void {
    this.summary.totalTests++;

    // A test may retry; only the final status matters for pass/fail counts,
    // but we flag it as "flaky" if it eventually passed after retries.
    switch (result.status) {
      case 'passed':
        this.summary.passed++;
        if (test.results.length > 1) this.summary.flaky++;
        break;
      case 'skipped':
        this.summary.skipped++;
        break;
      default:
        this.summary.failed++;
        this.summary.failures.push({
          title: test.titlePath().join(' > '),
          file: test.location.file,
          error: result.error?.message,
          duration: result.duration,
        });
    }
  }

  onEnd(_result: FullResult): void {
    this.summary.durationMs = Date.now() - this.startTime;

    const outputPath = path.resolve(process.cwd(), 'test-results', 'summary.json');
    fs.mkdirSync(path.dirname(outputPath), { recursive: true });
    fs.writeFileSync(outputPath, JSON.stringify(this.summary, null, 2));

    // Also print to stdout for quick CI inspection.
    console.log(JSON.stringify(this.summary, null, 2));
  }
}

export default JsonSummaryReporter;
