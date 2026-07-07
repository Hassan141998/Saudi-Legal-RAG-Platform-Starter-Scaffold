export default function Logo({ className = "h-9 w-9" }: { className?: string }) {
  return (
    <svg viewBox="0 0 48 48" className={className} fill="none" xmlns="http://www.w3.org/2000/svg">
      {/* Outer arc — evokes the balance of a scale */}
      <path
        d="M6 30c0 9 8 14 18 14s18-5 18-14"
        stroke="#B08D4F"
        strokeWidth="2"
        strokeLinecap="round"
      />
      {/* Eight-point star core — the same motif as the background weave, used once, large */}
      <g transform="translate(24 18)">
        <rect x="-9" y="-9" width="18" height="18" fill="#B08D4F" opacity="0.9" />
        <rect x="-9" y="-9" width="18" height="18" fill="#EFE9DC" opacity="0.15" transform="rotate(45)" />
      </g>
      <circle cx="24" cy="18" r="3" fill="#1B6E52" />
    </svg>
  );
}
