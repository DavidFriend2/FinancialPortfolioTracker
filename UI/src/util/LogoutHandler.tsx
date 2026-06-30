let logoutHandler: (() => void) | undefined;

export function setLogoutHandler(handler: () => void) {
    logoutHandler = handler;
}

export function handleLogout() {
    logoutHandler?.();
}