import { useState } from "react";
import Signup from "./Signup";
import SignIn from "./SignIn";
import NavigationLinks from "./NavigationLinks";
import "./theme.css";

export default function App() {
  const [page, setPage] = useState("signin");

  return (
    <div className="app-wrapper">
      {page === "signin" ? (
        <SignIn onSwitch={() => setPage("signup")} />
      ) : (
        <Signup onSwitch={() => setPage("signin")} />
      )}
      <NavigationLinks page={page} setPage={setPage} />
    </div>
  );
}
