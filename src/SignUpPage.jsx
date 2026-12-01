import SignUp from "./SignUp";

export default function SignUpPage({ onSwitch }) {
  return (
    <div>
      <SignUp />
      <p>
        <a href="#" onClick={e => { e.preventDefault(); onSwitch(); }}>
          Already have an account? Sign In
        </a>
      </p>
    </div>
  );
}