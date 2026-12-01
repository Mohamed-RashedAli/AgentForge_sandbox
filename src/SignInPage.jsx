import SignIn from "./SignIn";

export default function SignInPage({ onSwitch }) {
  return (
    <div>
      <SignIn />
      <p>
        <a href="#" onClick={e => { e.preventDefault(); onSwitch(); }}>
          Don’t have an account? Sign Up
        </a>
      </p>
    </div>
  );
}