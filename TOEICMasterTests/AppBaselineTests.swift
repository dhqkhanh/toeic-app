import Testing
@testable import TOEICMaster

/// Harness check: proves the unit-test bundle links against the app module.
/// Replace with behavior tests derived from approved feature specs.
@MainActor
struct AppBaselineTests {
    @Test func rootViewCanBeCreated() {
        _ = RootView()
    }
}
