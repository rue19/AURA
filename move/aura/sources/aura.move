module aura::aura {
    use sui::object::{Self, UID, ID};
    use sui::tx_context::{Self, TxContext};
    use sui::transfer;
    use sui::coin::{Self, Coin};
    use sui::balance::{Self, Balance};
    use sui::sui::SUI;
    use sui::event;
    use std::vector;
    use std::ascii::{String};

    // --- Errors ---
    const ENotActive: u64 = 0;
    const EUnauthorized: u64 = 1;
    const EBlockedProtocol: u64 = 2;
    const ENotAllowedProtocol: u64 = 3;
    const EExceedsBudgetCeiling: u64 = 4;
    const EInvalidCap: u64 = 5;
    const EInsufficientBalance: u64 = 6;

    // --- Structs ---

    struct Activity has store, copy, drop {
        amount: u64,
        protocol: address,
        action_type: String,
    }

    /// The Agent Wallet representing the user's autonomous fund manager.
    /// Shared object so that the agent and owner can interact with it.
    struct AgentWallet has key {
        id: UID,
        owner: address,
        agent: address,
        budget_ceiling: u64,
        spent_amount: u64,
        allowed_protocols: vector<address>,
        blocked_protocols: vector<address>,
        active: bool,
        balance: Balance<SUI>,
        activity_log: vector<Activity>,
    }

    /// Owner Capability given to the user to manage settings, deposit/withdraw,
    /// and revoke the agent wallet.
    struct OwnerCap has key, store {
        id: UID,
        wallet_id: ID,
    }

    // --- Events ---

    struct AgentCreated has copy, drop {
        wallet_id: ID,
        owner: address,
        agent: address,
        budget_ceiling: u64,
    }

    struct TransactionExecuted has copy, drop {
        wallet_id: ID,
        agent: address,
        amount: u64,
        protocol: address,
        action_type: String,
    }

    struct PolicyUpdated has copy, drop {
        wallet_id: ID,
        new_ceiling: u64,
        allowed_protocols: vector<address>,
        blocked_protocols: vector<address>,
    }

    struct AgentRevoked has copy, drop {
        wallet_id: ID,
        owner: address,
    }

    struct FundsDeposited has copy, drop {
        wallet_id: ID,
        sender: address,
        amount: u64,
    }

    struct FundsWithdrawn has copy, drop {
        wallet_id: ID,
        recipient: address,
        amount: u64,
    }

    // --- Public Functions ---

    /// Initializes a new AgentWallet.
    /// Creates a shared AgentWallet and transfers the OwnerCap to the sender.
    public entry fun initialize_agent(
        agent: address,
        budget_ceiling: u64,
        allowed_protocols: vector<address>,
        blocked_protocols: vector<address>,
        ctx: &mut TxContext
    ) {
        let sender = tx_context::sender(ctx);
        let wallet_uid = object::new(ctx);
        let wallet_id = object::uid_to_inner(&wallet_uid);

        let wallet = AgentWallet {
            id: wallet_uid,
            owner: sender,
            agent,
            budget_ceiling,
            spent_amount: 0,
            allowed_protocols,
            blocked_protocols,
            active: true,
            balance: balance::zero(),
            activity_log: vector::empty(),
        };

        let cap = OwnerCap {
            id: object::new(ctx),
            wallet_id,
        };

        // Emit creation event
        event::emit(AgentCreated {
            wallet_id,
            owner: sender,
            agent,
            budget_ceiling,
        });

        // Share the wallet object and transfer the owner capability
        transfer::share_object(wallet);
        transfer::public_transfer(cap, sender);
    }

    /// Executed by the agent to perform an allocation/action (e.g., swap, deposit).
    /// Enforces the guards: active, authorized (only agent can execute), not blocked, allowed list, and budget ceiling.
    public fun execute_action(
        wallet: &mut AgentWallet,
        amount: u64,
        protocol: address,
        action_type: String,
        ctx: &mut TxContext
    ): Coin<SUI> {
        let sender = tx_context::sender(ctx);

        // 1. Guard: Wallet must be active
        assert!(wallet.active, ENotActive);

        // 2. Guard: Only the authorized agent can execute
        assert!(sender == wallet.agent, EUnauthorized);

        // 3. Guard: Protocol must not be blocked
        assert!(!vector::contains(&wallet.blocked_protocols, &protocol), EBlockedProtocol);

        // 4. Guard: If allowed protocols list is not empty, protocol must be in it
        if (vector::length(&wallet.allowed_protocols) > 0) {
            assert!(vector::contains(&wallet.allowed_protocols, &protocol), ENotAllowedProtocol);
        };

        // 5. Guard: Budget Ceiling check
        assert!(wallet.spent_amount + amount <= wallet.budget_ceiling, EExceedsBudgetCeiling);

        // 6. Balance check
        assert!(balance::value(&wallet.balance) >= amount, EInsufficientBalance);

        // Update state
        wallet.spent_amount = wallet.spent_amount + amount;
        let activity = Activity {
            amount,
            protocol,
            action_type,
        };
        vector::push_back(&mut wallet.activity_log, activity);

        // Split funds to return
        let split_balance = balance::split(&mut wallet.balance, amount);
        let coin = coin::from_balance(split_balance, ctx);

        // Emit execution event
        event::emit(TransactionExecuted {
            wallet_id: object::uid_to_inner(&wallet.id),
            agent: sender,
            amount,
            protocol,
            action_type,
        });

        coin
    }

    /// Owner updates policies for the agent wallet (e.g., budget ceiling, protocol lists).
    public entry fun update_policy(
        wallet: &mut AgentWallet,
        cap: &OwnerCap,
        new_ceiling: u64,
        allowed_protocols: vector<address>,
        blocked_protocols: vector<address>,
        _ctx: &mut TxContext
    ) {
        let wallet_id = object::uid_to_inner(&wallet.id);
        assert!(cap.wallet_id == wallet_id, EInvalidCap);

        wallet.budget_ceiling = new_ceiling;
        wallet.allowed_protocols = allowed_protocols;
        wallet.blocked_protocols = blocked_protocols;

        event::emit(PolicyUpdated {
            wallet_id,
            new_ceiling,
            allowed_protocols,
            blocked_protocols,
        });
    }

    /// Owner revokes the agent wallet. Deactivates it permanently/instantly.
    public entry fun revoke_agent(
        wallet: &mut AgentWallet,
        cap: &OwnerCap,
        ctx: &mut TxContext
    ) {
        let wallet_id = object::uid_to_inner(&wallet.id);
        assert!(cap.wallet_id == wallet_id, EInvalidCap);

        wallet.active = false;
        wallet.agent = @0x0; // Clear the agent address

        event::emit(AgentRevoked {
            wallet_id,
            owner: tx_context::sender(ctx),
        });
    }

    /// Anyone can deposit funds to the agent wallet.
    public entry fun deposit(
        wallet: &mut AgentWallet,
        coin: Coin<SUI>,
        ctx: &mut TxContext
    ) {
        let amount = coin::value(&coin);
        let coin_balance = coin::into_balance(coin);
        balance::join(&mut wallet.balance, coin_balance);

        event::emit(FundsDeposited {
            wallet_id: object::uid_to_inner(&wallet.id),
            sender: tx_context::sender(ctx),
            amount,
        });
    }

    /// Owner withdraws funds from the agent wallet.
    public entry fun withdraw(
        wallet: &mut AgentWallet,
        cap: &OwnerCap,
        amount: u64,
        recipient: address,
        ctx: &mut TxContext
    ) {
        let wallet_id = object::uid_to_inner(&wallet.id);
        assert!(cap.wallet_id == wallet_id, EInvalidCap);
        assert!(balance::value(&wallet.balance) >= amount, EInsufficientBalance);

        let split_balance = balance::split(&mut wallet.balance, amount);
        let coin = coin::from_balance(split_balance, ctx);
        transfer::public_transfer(coin, recipient);

        event::emit(FundsWithdrawn {
            wallet_id,
            recipient,
            amount,
        });
    }

    // --- Accessors (for testing or queries) ---

    public fun is_active(wallet: &AgentWallet): bool {
        wallet.active
    }

    public fun budget_ceiling(wallet: &AgentWallet): u64 {
        wallet.budget_ceiling
    }

    public fun spent_amount(wallet: &AgentWallet): u64 {
        wallet.spent_amount
    }

    public fun balance_value(wallet: &AgentWallet): u64 {
        balance::value(&wallet.balance)
    }

    public fun agent(wallet: &AgentWallet): address {
        wallet.agent
    }

    public fun activity_log(wallet: &AgentWallet): &vector<Activity> {
        &wallet.activity_log
    }

    public fun activity_details(activity: &Activity): (u64, address, String) {
        (activity.amount, activity.protocol, activity.action_type)
    }
}
