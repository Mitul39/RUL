export default function HealthBadge({ status }) {
  const cls = status.toLowerCase();
  const dotColor =
    cls === 'healthy' ? 'var(--color-healthy-ring)' :
    cls === 'warning' ? 'var(--color-warning-ring)' :
    'var(--color-critical-ring)';

  return (
    <span className={`health-badge ${cls}`} id={`health-badge-${cls}`}>
      <span
        style={{
          width: 6,
          height: 6,
          borderRadius: '50%',
          background: dotColor,
          display: 'inline-block',
        }}
      />
      {status}
    </span>
  );
}
