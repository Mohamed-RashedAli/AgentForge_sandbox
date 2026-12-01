import { useState } from "react";
import SignInPage from "./SignInPage";
import SignUpPage from "./SignUpPage";

export default function App() {
  const [page, setPage] = useState("signin");
  return page === "signin" ? (
    <SignInPage onSwitch={() => setPage("signup")} />
  ) : (
    <SignUpPage onSwitch={() => setPage("signin")} />
  );
}
