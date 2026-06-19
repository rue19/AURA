#[test_only]
module aura::aura_tests {
    use sui::test_scenario::{Self};
    use sui::coin::{Self};
    use sui::sui::SUI;
    use std::vector;
    use std::ascii;
    use aura::aura::{Self, AgentWallet, OwnerCap};

    // Error codes from aura.move (need to match exactly)
    const ENotActive: u64 = 0;
    const EBlockedProtocol: u64 = 2;
    const ENotAllowedProtocol: u64 = 3;
    const EExceedsBudgetCeiling: u64 = 4;

    #[test]
    fun test_initialization_and_deposit() {
        let owner = @0x100;
        let agent = @0x200;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        // Init
        aura::initialize_agent(
            agent,
            1000,
            vector::empty(),
            vector::empty(),
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let cap = test_scenario::take_from_sender<OwnerCap>(scenario);

            assert!(aura::is_active(&wallet), 0);
            assert!(aura::budget_ceiling(&wallet) == 1000, 1);
            assert!(aura::spent_amount(&wallet) == 0, 2);
            assert!(aura::balance_value(&wallet) == 0, 3);
            assert!(aura::agent(&wallet) == agent, 4);

            // Deposit
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            assert!(aura::balance_value(&wallet) == 500, 5);

            test_scenario::return_shared(wallet);
            test_scenario::return_to_sender(scenario, cap);
        };
        test_scenario::end(scenario_val);
    }

    #[test]
    fun test_execution_within_limits() {
        let owner = @0x100;
        let agent = @0x200;
        let protocol = @0x300;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        aura::initialize_agent(
            agent,
            1000,
            vector::empty(),
            vector::empty(),
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            test_scenario::return_shared(wallet);
        };

        // Execute by Agent
        test_scenario::next_tx(scenario, agent);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let action = ascii::string(b"deposit");
            let coin = aura::execute_action(&mut wallet, 200, protocol, action, test_scenario::ctx(scenario));
            
            assert!(aura::spent_amount(&wallet) == 200, 0);
            assert!(aura::balance_value(&wallet) == 300, 1);
            assert!(coin::value(&coin) == 200, 2);
            
            // Check activity log
            let logs = aura::activity_log(&wallet);
            assert!(vector::length(logs) == 1, 3);
            
            coin::burn_for_testing(coin);
            test_scenario::return_shared(wallet);
        };
        test_scenario::end(scenario_val);
    }

    #[test]
    #[expected_failure(abort_code = ENotActive)]
    fun test_failure_revoked() {
        let owner = @0x100;
        let agent = @0x200;
        let protocol = @0x300;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        aura::initialize_agent(
            agent,
            1000,
            vector::empty(),
            vector::empty(),
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let cap = test_scenario::take_from_sender<OwnerCap>(scenario);
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            
            // Revoke
            aura::revoke_agent(&mut wallet, &cap, test_scenario::ctx(scenario));
            
            test_scenario::return_shared(wallet);
            test_scenario::return_to_sender(scenario, cap);
        };

        // Execution should fail because active is false
        test_scenario::next_tx(scenario, agent);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let action = ascii::string(b"deposit");
            let coin = aura::execute_action(&mut wallet, 200, protocol, action, test_scenario::ctx(scenario));
            coin::burn_for_testing(coin);
            test_scenario::return_shared(wallet);
        };
        test_scenario::end(scenario_val);
    }

    #[test]
    #[expected_failure(abort_code = EExceedsBudgetCeiling)]
    fun test_failure_exceed_budget() {
        let owner = @0x100;
        let agent = @0x200;
        let protocol = @0x300;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        aura::initialize_agent(
            agent,
            100, // Budget limit is 100
            vector::empty(),
            vector::empty(),
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            test_scenario::return_shared(wallet);
        };

        // Try to execute action for 150 (exceeds budget 100)
        test_scenario::next_tx(scenario, agent);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let action = ascii::string(b"deposit");
            let coin = aura::execute_action(&mut wallet, 150, protocol, action, test_scenario::ctx(scenario));
            coin::burn_for_testing(coin);
            test_scenario::return_shared(wallet);
        };
        test_scenario::end(scenario_val);
    }

    #[test]
    #[expected_failure(abort_code = EBlockedProtocol)]
    fun test_failure_blocked_protocol() {
        let owner = @0x100;
        let agent = @0x200;
        let protocol = @0x300;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        let blocked = vector::empty();
        vector::push_back(&mut blocked, protocol);

        aura::initialize_agent(
            agent,
            1000,
            vector::empty(),
            blocked,
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            test_scenario::return_shared(wallet);
        };

        // Try to execute action for blocked protocol
        test_scenario::next_tx(scenario, agent);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let action = ascii::string(b"deposit");
            let coin = aura::execute_action(&mut wallet, 50, protocol, action, test_scenario::ctx(scenario));
            coin::burn_for_testing(coin);
            test_scenario::return_shared(wallet);
        };
        test_scenario::end(scenario_val);
    }

    #[test]
    #[expected_failure(abort_code = ENotAllowedProtocol)]
    fun test_failure_not_allowed_protocol() {
        let owner = @0x100;
        let agent = @0x200;
        let protocol1 = @0x300;
        let protocol2 = @0x400;
        
        let scenario_val = test_scenario::begin(owner);
        let scenario = &mut scenario_val;

        let allowed = vector::empty();
        vector::push_back(&mut allowed, protocol1);

        aura::initialize_agent(
            agent,
            1000,
            allowed,
            vector::empty(),
            test_scenario::ctx(scenario)
        );

        test_scenario::next_tx(scenario, owner);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let coin = coin::mint_for_testing<SUI>(500, test_scenario::ctx(scenario));
            aura::deposit(&mut wallet, coin, test_scenario::ctx(scenario));
            test_scenario::return_shared(wallet);
        };

        // Try to execute action for protocol2 (not in allowed list)
        test_scenario::next_tx(scenario, agent);
        {
            let wallet = test_scenario::take_shared<AgentWallet>(scenario);
            let action = ascii::string(b"deposit");
            let coin = aura::execute_action(&mut wallet, 50, protocol2, action, test_scenario::ctx(scenario));
            coin::burn_for_testing(coin);
            test_scenario::return_shared(wallet);
        };
        test_scenario::end(scenario_val);
    }
}
