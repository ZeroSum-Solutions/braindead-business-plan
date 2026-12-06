import type { ReactNode } from "react";

function Stage({ marking, title, children }: { marking: string; title: ReactNode; children?: ReactNode }) {
  return (
    <div className="zs-stage">
      <section className="zs-stage__panel">
        <p className="zs-stage__marking">{marking}</p>
        <h1 className="zs-stage__title">{title}</h1>
        {children}
      </section>
    </div>
  );
}

export function LoadingState() {
  return <Stage marking="Canvas" title={<>Opening the <em>board</em></>} />;
}

export function EmptyState({ onLoadSample, error }: { onLoadSample: () => void; error: string | null }) {
  return (
    <Stage marking="Canvas" title={<>An empty <em>board</em></>}>
      <p className="zs-stage__body">There is no saved project in this browser yet. Load the sample to see three artboards.</p>
      {error && <p className="zs-stage__detail">{error}</p>}
      <div className="zs-stage__actions">
        <button type="button" className="zs-button zs-button--primary" onClick={onLoadSample}>
          Load sample project
        </button>
      </div>
    </Stage>
  );
}

export function ErrorState({ message }: { message: string }) {
  return (
    <Stage marking="Canvas" title={<>The saved project could not be <em>read</em></>}>
      <p className="zs-stage__body">Nothing was overwritten. The stored entry stays as it is.</p>
      <p className="zs-stage__detail" data-testid="error-detail">
        {message}
      </p>
    </Stage>
  );
}

export function NoViewsState() {
  return <Stage marking="Canvas" title={<>No view is <em>registered</em></>} />;
}
