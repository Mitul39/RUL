import { useEffect, useRef, useState } from 'react';

export default function RULGauge({ rul, size = 80 }) {
  const [animatedRul, setAnimatedRul] = useState(0);
  const animRef = useRef(null);

  const maxRul = 125;
  const pct = Math.min(Math.max(rul, 0) / maxRul, 1);
  const radius = (size - 10) / 2;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference * (1 - pct);

  const color =
    rul > 60 ? 'var(--color-healthy-ring)' :
    rul > 30 ? 'var(--color-warning-ring)' :
    'var(--color-critical-ring)';

  useEffect(() => {
    const duration = 600;
    const startTime = performance.now();

    const animate = (now) => {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      setAnimatedRul(Math.round(rul * eased));
      if (progress < 1) {
        animRef.current = requestAnimationFrame(animate);
      }
    };

    animRef.current = requestAnimationFrame(animate);
    return () => cancelAnimationFrame(animRef.current);
  }, [rul]);

  return (
    <div style={{ position: 'relative', width: size, height: size, flexShrink: 0 }}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
        <circle
          cx={size / 2} cy={size / 2} r={radius}
          fill="none"
          stroke="#F2F4F7"
          strokeWidth="4.5"
        />
        <circle
          cx={size / 2} cy={size / 2} r={radius}
          fill="none"
          stroke={color}
          strokeWidth="4.5"
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={strokeDashoffset}
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
          style={{
            transition: 'stroke-dashoffset 0.65s cubic-bezier(0.4, 0, 0.2, 1)',
          }}
        />
      </svg>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <span
          className="tabular-nums"
          style={{
            fontWeight: 600,
            fontSize: size * 0.24,
            color: 'var(--text-primary)',
            lineHeight: 1,
          }}
        >
          {animatedRul}
        </span>
        <span
          style={{
            fontSize: size * 0.11,
            color: 'var(--text-muted)',
            fontWeight: 400,
            marginTop: 2,
          }}
        >
          cycles
        </span>
      </div>
    </div>
  );
}
