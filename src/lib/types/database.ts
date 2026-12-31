// Fichier GÉNÉRÉ par `pnpm db:types` depuis les migrations du dépôt (supabase/migrations).
// Ne pas le modifier à la main : la CI le régénère et compare (`pnpm db:types:verifier`).

export type Json = string | number | boolean | null | { [key: string]: Json | undefined } | Json[];

export type Database = {
	public: {
		Tables: {
			academic_periods: {
				Row: {
					color: string | null;
					created_at: string | null;
					end_date: string;
					id: string;
					metadata: Json | null;
					name: string;
					period_order: number;
					school_year_id: string;
					start_date: string;
					type: string;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					color?: string | null;
					created_at?: string | null;
					end_date: string;
					id?: string;
					metadata?: Json | null;
					name: string;
					period_order: number;
					school_year_id: string;
					start_date: string;
					type: string;
					updated_at?: string | null;
				};
				Update: {
					color?: string | null;
					created_at?: string | null;
					end_date?: string;
					id?: string;
					metadata?: Json | null;
					name?: string;
					period_order?: number;
					school_year_id?: string;
					start_date?: string;
					type?: string;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'academic_periods_school_year_id_fkey';
						columns: ['school_year_id'];
						isOneToOne: false;
						referencedRelation: 'school_years';
						referencedColumns: ['id'];
					}
				];
			};
			account_deletion_audit: {
				Row: {
					cleanup_result: Json | null;
					completed_at: string | null;
					email_hash: string;
					error_message: string | null;
					id: string;
					ip_address: unknown;
					requested_at: string;
					requested_by: string | null;
					status: string;
					storage_removed_at: string | null;
					user_agent: string | null;
					user_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					cleanup_result?: Json | null;
					completed_at?: string | null;
					email_hash: string;
					error_message?: string | null;
					id?: string;
					ip_address?: unknown;
					requested_at?: string;
					requested_by?: string | null;
					status: string;
					storage_removed_at?: string | null;
					user_agent?: string | null;
					user_id?: string | null;
				};
				Update: {
					cleanup_result?: Json | null;
					completed_at?: string | null;
					email_hash?: string;
					error_message?: string | null;
					id?: string;
					ip_address?: unknown;
					requested_at?: string;
					requested_by?: string | null;
					status?: string;
					storage_removed_at?: string | null;
					user_agent?: string | null;
					user_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'account_deletion_audit_requested_by_fkey';
						columns: ['requested_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'account_deletion_audit_requested_by_fkey';
						columns: ['requested_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'account_deletion_audit_requested_by_fkey';
						columns: ['requested_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			achievement_events: {
				Row: {
					created_at: string;
					event_data: NonNullable<Json>;
					event_type: string;
					id: string;
					processed: boolean;
					processed_at: string | null;
					processing_error: string | null;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					event_data?: NonNullable<Json>;
					event_type: string;
					id?: string;
					processed?: boolean;
					processed_at?: string | null;
					processing_error?: string | null;
					student_id: string;
				};
				Update: {
					created_at?: string;
					event_data?: NonNullable<Json>;
					event_type?: string;
					id?: string;
					processed?: boolean;
					processed_at?: string | null;
					processing_error?: string | null;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'achievement_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'achievement_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'achievement_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			achievement_migrations: {
				Row: {
					id: string;
					metadata: Json | null;
					migrated_at: string;
					migration_name: string;
					records_migrated: number | null;
				};
				ComputedFields: never;
				Insert: {
					id?: string;
					metadata?: Json | null;
					migrated_at?: string;
					migration_name: string;
					records_migrated?: number | null;
				};
				Update: {
					id?: string;
					metadata?: Json | null;
					migrated_at?: string;
					migration_name?: string;
					records_migrated?: number | null;
				};
				Relationships: [];
			};
			achievement_progress: {
				Row: {
					achievement_id: string;
					completed_at: string | null;
					context_key: string | null;
					current_value: number;
					id: string;
					is_active: boolean;
					progress_percentage: number | null;
					started_at: string;
					student_id: string;
					target_value: number;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					achievement_id: string;
					completed_at?: string | null;
					context_key?: string | null;
					current_value?: number;
					id?: string;
					is_active?: boolean;
					progress_percentage?: never;
					started_at?: string;
					student_id: string;
					target_value: number;
					updated_at?: string;
				};
				Update: {
					achievement_id?: string;
					completed_at?: string | null;
					context_key?: string | null;
					current_value?: number;
					id?: string;
					is_active?: boolean;
					progress_percentage?: never;
					started_at?: string;
					student_id?: string;
					target_value?: number;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'achievement_progress_achievement_id_fkey';
						columns: ['achievement_id'];
						isOneToOne: false;
						referencedRelation: 'achievements';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'achievement_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'achievement_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'achievement_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			achievement_stats_metadata: {
				Row: {
					changes_since_refresh: number;
					id: number;
					last_refresh: string;
				};
				ComputedFields: never;
				Insert: {
					changes_since_refresh?: number;
					id?: number;
					last_refresh?: string;
				};
				Update: {
					changes_since_refresh?: number;
					id?: number;
					last_refresh?: string;
				};
				Relationships: [];
			};
			achievements: {
				Row: {
					category: string | null;
					context: string;
					created_at: string;
					description: string;
					display_order: number;
					icon: string;
					id: string;
					is_active: boolean;
					metadata: NonNullable<Json>;
					name: string;
					unlock_type: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					category?: string | null;
					context: string;
					created_at?: string;
					description: string;
					display_order?: number;
					icon: string;
					id: string;
					is_active?: boolean;
					metadata?: NonNullable<Json>;
					name: string;
					unlock_type: string;
					updated_at?: string;
				};
				Update: {
					category?: string | null;
					context?: string;
					created_at?: string;
					description?: string;
					display_order?: number;
					icon?: string;
					id?: string;
					is_active?: boolean;
					metadata?: NonNullable<Json>;
					name?: string;
					unlock_type?: string;
					updated_at?: string;
				};
				Relationships: [];
			};
			app_config: {
				Row: {
					description: string | null;
					key: string;
					updated_at: string;
					updated_by: string | null;
					value: string;
				};
				ComputedFields: never;
				Insert: {
					description?: string | null;
					key: string;
					updated_at?: string;
					updated_by?: string | null;
					value: string;
				};
				Update: {
					description?: string | null;
					key?: string;
					updated_at?: string;
					updated_by?: string | null;
					value?: string;
				};
				Relationships: [];
			};
			audit_logs: {
				Row: {
					action: string;
					created_at: string;
					id: string;
					ip_address: string | null;
					new_values: Json | null;
					old_values: Json | null;
					record_id: string | null;
					table_name: string;
					user_agent: string | null;
					user_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					action: string;
					created_at?: string;
					id?: string;
					ip_address?: string | null;
					new_values?: Json | null;
					old_values?: Json | null;
					record_id?: string | null;
					table_name: string;
					user_agent?: string | null;
					user_id?: string | null;
				};
				Update: {
					action?: string;
					created_at?: string;
					id?: string;
					ip_address?: string | null;
					new_values?: Json | null;
					old_values?: Json | null;
					record_id?: string | null;
					table_name?: string;
					user_agent?: string | null;
					user_id?: string | null;
				};
				Relationships: [];
			};
			avatar_catalog: {
				Row: {
					active: boolean;
					available_from: string | null;
					available_until: string | null;
					family: string;
					image_path: string;
					key: string;
					name: string;
					price: number;
					sort_order: number;
				};
				ComputedFields: never;
				Insert: {
					active?: boolean;
					available_from?: string | null;
					available_until?: string | null;
					family: string;
					image_path: string;
					key: string;
					name: string;
					price: number;
					sort_order?: number;
				};
				Update: {
					active?: boolean;
					available_from?: string | null;
					available_until?: string | null;
					family?: string;
					image_path?: string;
					key?: string;
					name?: string;
					price?: number;
					sort_order?: number;
				};
				Relationships: [];
			};
			background_job_runs: {
				Row: {
					completed_at: string | null;
					error_message: string | null;
					execution_time_ms: number | null;
					id: string;
					job_name: string;
					metadata: Json | null;
					started_at: string;
					status: string;
				};
				ComputedFields: never;
				Insert: {
					completed_at?: string | null;
					error_message?: string | null;
					execution_time_ms?: number | null;
					id?: string;
					job_name: string;
					metadata?: Json | null;
					started_at?: string;
					status: string;
				};
				Update: {
					completed_at?: string | null;
					error_message?: string | null;
					execution_time_ms?: number | null;
					id?: string;
					job_name?: string;
					metadata?: Json | null;
					started_at?: string;
					status?: string;
				};
				Relationships: [];
			};
			blockly_exercise_assignments: {
				Row: {
					assigned_by: string;
					class_id: string | null;
					created_at: string;
					due_date: string | null;
					exercise_id: string;
					id: string;
					max_attempts: number | null;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_by: string;
					class_id?: string | null;
					created_at?: string;
					due_date?: string | null;
					exercise_id: string;
					id?: string;
					max_attempts?: number | null;
					student_id?: string | null;
				};
				Update: {
					assigned_by?: string;
					class_id?: string | null;
					created_at?: string;
					due_date?: string | null;
					exercise_id?: string;
					id?: string;
					max_attempts?: number | null;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'blockly_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'blockly_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			blockly_exercise_attempts: {
				Row: {
					assignment_id: string | null;
					attempt_number: number;
					created_at: string;
					exercise_id: string;
					exercise_updated_at: string;
					id: string;
					is_correct: boolean;
					is_late: boolean;
					program: NonNullable<Json>;
					student_id: string;
					verdict: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					assignment_id?: string | null;
					attempt_number: number;
					created_at?: string;
					exercise_id: string;
					exercise_updated_at: string;
					id?: string;
					is_correct: boolean;
					is_late?: boolean;
					program: NonNullable<Json>;
					student_id: string;
					verdict: NonNullable<Json>;
				};
				Update: {
					assignment_id?: string | null;
					attempt_number?: number;
					created_at?: string;
					exercise_id?: string;
					exercise_updated_at?: string;
					id?: string;
					is_correct?: boolean;
					is_late?: boolean;
					program?: NonNullable<Json>;
					student_id?: string;
					verdict?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'blockly_exercise_attempts_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'blockly_exercise_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_attempts_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'blockly_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'blockly_exercise_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercise_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			blockly_exercise_solutions: {
				Row: {
					configuration: NonNullable<Json>;
					exercise_id: string;
					solution: NonNullable<Json>;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					configuration: NonNullable<Json>;
					exercise_id: string;
					solution: NonNullable<Json>;
					updated_at?: string;
				};
				Update: {
					configuration?: NonNullable<Json>;
					exercise_id?: string;
					solution?: NonNullable<Json>;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'blockly_exercise_solutions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: true;
						referencedRelation: 'blockly_exercises';
						referencedColumns: ['id'];
					}
				];
			};
			blockly_exercises: {
				Row: {
					archived_at: string | null;
					author_id: string;
					created_at: string;
					id: string;
					instructions: string;
					is_public: boolean;
					level: string;
					starter: NonNullable<Json>;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					author_id: string;
					created_at?: string;
					id?: string;
					instructions?: string;
					is_public?: boolean;
					level?: string;
					starter?: NonNullable<Json>;
					title: string;
					updated_at?: string;
				};
				Update: {
					archived_at?: string | null;
					author_id?: string;
					created_at?: string;
					id?: string;
					instructions?: string;
					is_public?: boolean;
					level?: string;
					starter?: NonNullable<Json>;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'blockly_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'blockly_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'blockly_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			bonus_history: {
				Row: {
					class_id: string | null;
					created_at: string;
					created_by: string | null;
					delta: number;
					id: string;
					reason: string | null;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					delta: number;
					id?: string;
					reason?: string | null;
					student_id: string;
				};
				Update: {
					class_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					delta?: number;
					id?: string;
					reason?: string | null;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'bonus_history_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bonus_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bonus_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bonus_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bonus_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bonus_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bonus_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			buddy_skins: {
				Row: {
					description: string | null;
					id: string;
					image_path: string;
					is_enabled: boolean;
					name: string;
					palotin_type: string;
					sort_order: number;
					unlock_method: string;
					unlock_requirement: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					description?: string | null;
					id?: string;
					image_path: string;
					is_enabled?: boolean;
					name: string;
					palotin_type: string;
					sort_order?: number;
					unlock_method: string;
					unlock_requirement?: NonNullable<Json>;
				};
				Update: {
					description?: string | null;
					id?: string;
					image_path?: string;
					is_enabled?: boolean;
					name?: string;
					palotin_type?: string;
					sort_order?: number;
					unlock_method?: string;
					unlock_requirement?: NonNullable<Json>;
				};
				Relationships: [];
			};
			bug_reports: {
				Row: {
					auto_generated: boolean | null;
					category: string;
					created_at: string;
					description: string;
					id: string;
					page_url: string | null;
					resolution_notes: string | null;
					resolved_at: string | null;
					resolved_by: string | null;
					screenshot_path: string | null;
					screenshot_url: string | null;
					session_context: Json | null;
					severity: string;
					status: string;
					title: string;
					updated_at: string;
					user_agent: string | null;
					user_id: string;
					viewport_size: string | null;
				};
				ComputedFields: never;
				Insert: {
					auto_generated?: boolean | null;
					category: string;
					created_at?: string;
					description: string;
					id?: string;
					page_url?: string | null;
					resolution_notes?: string | null;
					resolved_at?: string | null;
					resolved_by?: string | null;
					screenshot_path?: string | null;
					screenshot_url?: string | null;
					session_context?: Json | null;
					severity?: string;
					status?: string;
					title: string;
					updated_at?: string;
					user_agent?: string | null;
					user_id: string;
					viewport_size?: string | null;
				};
				Update: {
					auto_generated?: boolean | null;
					category?: string;
					created_at?: string;
					description?: string;
					id?: string;
					page_url?: string | null;
					resolution_notes?: string | null;
					resolved_at?: string | null;
					resolved_by?: string | null;
					screenshot_path?: string | null;
					screenshot_url?: string | null;
					session_context?: Json | null;
					severity?: string;
					status?: string;
					title?: string;
					updated_at?: string;
					user_agent?: string | null;
					user_id?: string;
					viewport_size?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'bug_reports_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bug_reports_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bug_reports_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bug_reports_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bug_reports_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bug_reports_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			bug_reports_config: {
				Row: {
					auto_report_enabled: boolean;
					fab_enabled: boolean;
					freeze_detection_enabled: boolean;
					freeze_prompt_enabled: boolean;
					id: string;
					singleton_key: string;
					updated_at: string;
					updated_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					auto_report_enabled?: boolean;
					fab_enabled?: boolean;
					freeze_detection_enabled?: boolean;
					freeze_prompt_enabled?: boolean;
					id?: string;
					singleton_key?: string;
					updated_at?: string;
					updated_by?: string | null;
				};
				Update: {
					auto_report_enabled?: boolean;
					fab_enabled?: boolean;
					freeze_detection_enabled?: boolean;
					freeze_prompt_enabled?: boolean;
					id?: string;
					singleton_key?: string;
					updated_at?: string;
					updated_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'bug_reports_config_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'bug_reports_config_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'bug_reports_config_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			busy_calendars: {
				Row: {
					created_at: string;
					id: string;
					name: string;
					teacher_id: string;
					url: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					name: string;
					teacher_id: string;
					url: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					name?: string;
					teacher_id?: string;
					url?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'busy_calendars_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'busy_calendars_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'busy_calendars_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			chapter_blockly_exercises: {
				Row: {
					blockly_exercise_id: string;
					chapter_id: string | null;
					created_at: string;
					display_order: number;
					hidden: boolean;
					id: string;
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					source_id: string | null;
					template_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					blockly_exercise_id: string;
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
				};
				Update: {
					blockly_exercise_id?: string;
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_blockly_exercises_blockly_exercise_id_fkey';
						columns: ['blockly_exercise_id'];
						isOneToOne: false;
						referencedRelation: 'blockly_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_blockly_exercises_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_blockly_exercises_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_blockly_exercises_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_blockly_exercises_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_blockly_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_blockly_exercises_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_checklist_items: {
				Row: {
					chapter_id: string | null;
					content: string;
					created_at: string;
					description: string | null;
					display_order: number;
					group_name: string | null;
					hidden: boolean;
					id: string;
					practice_template_ids: string[];
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					source_id: string | null;
					template_id: string | null;
					test_template_ids: string[];
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					content: string;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					group_name?: string | null;
					hidden?: boolean;
					id?: string;
					practice_template_ids?: string[];
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
					test_template_ids?: string[];
					updated_at?: string;
				};
				Update: {
					chapter_id?: string | null;
					content?: string;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					group_name?: string | null;
					hidden?: boolean;
					id?: string;
					practice_template_ids?: string[];
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
					test_template_ids?: string[];
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_checklist_items_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_checklist_items_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_checklist_items_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_checklist_items_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_checklist_items';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_checklist_items_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_decks: {
				Row: {
					chapter_id: string;
					created_at: string;
					deck_id: string;
					deck_section_id: string | null;
					display_order: number;
					id: string;
					mode: string;
					published_at: string | null;
					section_id: string | null;
					section_order: number;
				};
				ComputedFields: never;
				Insert: {
					chapter_id: string;
					created_at?: string;
					deck_id: string;
					deck_section_id?: string | null;
					display_order?: number;
					id?: string;
					mode?: string;
					published_at?: string | null;
					section_id?: string | null;
					section_order?: number;
				};
				Update: {
					chapter_id?: string;
					created_at?: string;
					deck_id?: string;
					deck_section_id?: string | null;
					display_order?: number;
					id?: string;
					mode?: string;
					published_at?: string | null;
					section_id?: string | null;
					section_order?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_decks_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_decks_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'chapter_decks_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_decks_deck_section_fkey';
						columns: ['deck_section_id', 'deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_deck_sections';
						referencedColumns: ['id', 'deck_id'];
					},
					{
						foreignKeyName: 'chapter_decks_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					}
				];
			};
			chapter_documents: {
				Row: {
					chapter_id: string | null;
					created_at: string;
					description: string | null;
					display_order: number;
					file_name: string | null;
					file_size: number | null;
					google_drive_url: string | null;
					google_file_id: string | null;
					hidden: boolean;
					id: string;
					mime_type: string | null;
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					source_id: string | null;
					source_type: string;
					storage_path: string | null;
					template_id: string | null;
					thumbnail_url: string | null;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					file_name?: string | null;
					file_size?: number | null;
					google_drive_url?: string | null;
					google_file_id?: string | null;
					hidden?: boolean;
					id?: string;
					mime_type?: string | null;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					source_type?: string;
					storage_path?: string | null;
					template_id?: string | null;
					thumbnail_url?: string | null;
					title: string;
					updated_at?: string;
				};
				Update: {
					chapter_id?: string | null;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					file_name?: string | null;
					file_size?: number | null;
					google_drive_url?: string | null;
					google_file_id?: string | null;
					hidden?: boolean;
					id?: string;
					mime_type?: string | null;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					source_type?: string;
					storage_path?: string | null;
					template_id?: string | null;
					thumbnail_url?: string | null;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_documents_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_documents_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_documents_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_documents_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_documents';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_documents_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_exercises: {
				Row: {
					chapter_id: string | null;
					created_at: string;
					display_order: number;
					exercise_id: string;
					hidden: boolean;
					id: string;
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					source_id: string | null;
					template_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					exercise_id: string;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
				};
				Update: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					exercise_id?: string;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_exercises_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_exercises_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'chapter_exercises_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_exercises_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_exercises_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_exercises_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_exercises_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_sections: {
				Row: {
					chapter_id: string | null;
					created_at: string;
					display_order: number;
					hidden: boolean;
					id: string;
					source_id: string | null;
					template_id: string | null;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					source_id?: string | null;
					template_id?: string | null;
					title: string;
					updated_at?: string;
				};
				Update: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					source_id?: string | null;
					template_id?: string | null;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_sections_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_sections_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_sections_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_series: {
				Row: {
					chapter_id: string | null;
					created_at: string;
					display_order: number;
					form: string;
					hidden: boolean;
					id: string;
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					series_id: string;
					source_id: string | null;
					template_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					form?: string;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					series_id: string;
					source_id?: string | null;
					template_id?: string | null;
				};
				Update: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					form?: string;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					series_id?: string;
					source_id?: string | null;
					template_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_series_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_series_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_series_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_series_series_id_fkey';
						columns: ['series_id'];
						isOneToOne: false;
						referencedRelation: 'series';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_series_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_series';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_series_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_template_instantiations: {
				Row: {
					chapter_id: string;
					id: string;
					instantiated_at: string;
					is_detached: boolean;
					template_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					chapter_id: string;
					id?: string;
					instantiated_at?: string;
					is_detached?: boolean;
					template_id?: string | null;
				};
				Update: {
					chapter_id?: string;
					id?: string;
					instantiated_at?: string;
					is_detached?: boolean;
					template_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_template_instantiations_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: true;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_template_instantiations_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_template_points: {
				Row: {
					created_at: string;
					point_id: string;
					template_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					point_id: string;
					template_id: string;
				};
				Update: {
					created_at?: string;
					point_id?: string;
					template_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_template_points_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_template_points_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					}
				];
			};
			chapter_templates: {
				Row: {
					color: string | null;
					created_at: string;
					created_by: string;
					description: string | null;
					grades: string[];
					icon: string | null;
					id: string;
					instantiation_count: number;
					status: string;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					color?: string | null;
					created_at?: string;
					created_by: string;
					description?: string | null;
					grades?: string[];
					icon?: string | null;
					id?: string;
					instantiation_count?: number;
					status?: string;
					title: string;
					updated_at?: string;
				};
				Update: {
					color?: string | null;
					created_at?: string;
					created_by?: string;
					description?: string | null;
					grades?: string[];
					icon?: string | null;
					id?: string;
					instantiation_count?: number;
					status?: string;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'chapter_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			chapter_worksheets: {
				Row: {
					chapter_id: string | null;
					created_at: string;
					display_order: number;
					hidden: boolean;
					id: string;
					published_at: string | null;
					retired_at: string | null;
					section_id: string | null;
					section_order: number;
					source_id: string | null;
					template_id: string | null;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
					worksheet_id: string;
				};
				Update: {
					chapter_id?: string | null;
					created_at?: string;
					display_order?: number;
					hidden?: boolean;
					id?: string;
					published_at?: string | null;
					retired_at?: string | null;
					section_id?: string | null;
					section_order?: number;
					source_id?: string | null;
					template_id?: string | null;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'chapter_worksheets_chapter_id_fkey';
						columns: ['chapter_id'];
						isOneToOne: false;
						referencedRelation: 'class_chapters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_worksheets_section_fkey';
						columns: ['section_id', 'chapter_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'chapter_id'];
					},
					{
						foreignKeyName: 'chapter_worksheets_section_modele_fkey';
						columns: ['section_id', 'template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_sections';
						referencedColumns: ['id', 'template_id'];
					},
					{
						foreignKeyName: 'chapter_worksheets_source_id_fkey';
						columns: ['source_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_worksheets';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_worksheets_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_templates';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'chapter_worksheets_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			class_carnet_settings: {
				Row: {
					class_id: string;
					enabled: boolean;
					evaluation_missed_alert: boolean;
					inactivity_days: number;
					overdue_reviews_days: number;
					quarterly_message: boolean;
					updated_at: string;
					updated_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					enabled?: boolean;
					evaluation_missed_alert?: boolean;
					inactivity_days?: number;
					overdue_reviews_days?: number;
					quarterly_message?: boolean;
					updated_at?: string;
					updated_by?: string | null;
				};
				Update: {
					class_id?: string;
					enabled?: boolean;
					evaluation_missed_alert?: boolean;
					inactivity_days?: number;
					overdue_reviews_days?: number;
					quarterly_message?: boolean;
					updated_at?: string;
					updated_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'class_carnet_settings_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: true;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_carnet_settings_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'class_carnet_settings_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_carnet_settings_updated_by_fkey';
						columns: ['updated_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			class_chapters: {
				Row: {
					class_id: string;
					color: string | null;
					created_at: string;
					description: string | null;
					display_order: number;
					icon: string | null;
					id: string;
					is_visible: boolean;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					color?: string | null;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					icon?: string | null;
					id?: string;
					is_visible?: boolean;
					title: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					color?: string | null;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					icon?: string | null;
					id?: string;
					is_visible?: boolean;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_chapters_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_course_share_tokens: {
				Row: {
					access_count: number;
					class_id: string;
					created_at: string;
					created_by: string | null;
					expires_at: string | null;
					id: string;
					is_active: boolean;
					last_accessed_at: string | null;
					token: string;
				};
				ComputedFields: never;
				Insert: {
					access_count?: number;
					class_id: string;
					created_at?: string;
					created_by?: string | null;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token: string;
				};
				Update: {
					access_count?: number;
					class_id?: string;
					created_at?: string;
					created_by?: string | null;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_course_share_tokens_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_course_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'class_course_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_course_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			class_group_members: {
				Row: {
					class_id: string;
					created_at: string;
					group_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					group_id: string;
					student_id: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					group_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_group_members_group';
						columns: ['group_id', 'class_id'];
						isOneToOne: false;
						referencedRelation: 'class_groups';
						referencedColumns: ['id', 'class_id'];
					},
					{
						foreignKeyName: 'class_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'class_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			class_groups: {
				Row: {
					class_id: string;
					created_at: string;
					id: string;
					name: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					id?: string;
					name: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					id?: string;
					name?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_groups_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_holiday_settings: {
				Row: {
					academy: string | null;
					class_id: string;
					imported_periods: string[];
					mode: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					academy?: string | null;
					class_id: string;
					imported_periods?: string[];
					mode?: string;
					updated_at?: string;
				};
				Update: {
					academy?: string | null;
					class_id?: string;
					imported_periods?: string[];
					mode?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_holiday_settings_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: true;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_holidays: {
				Row: {
					class_id: string;
					created_at: string;
					end_date: string;
					id: string;
					name: string;
					start_date: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					end_date: string;
					id?: string;
					name: string;
					start_date: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					end_date?: string;
					id?: string;
					name?: string;
					start_date?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_holidays_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_journal_entries: {
				Row: {
					assessment_worksheet_ids: string[];
					class_id: string;
					created_at: string;
					entry_date: string;
					id: string;
					is_published: boolean;
					lesson_content: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					assessment_worksheet_ids?: string[];
					class_id: string;
					created_at?: string;
					entry_date: string;
					id?: string;
					is_published?: boolean;
					lesson_content?: string | null;
					updated_at?: string;
				};
				Update: {
					assessment_worksheet_ids?: string[];
					class_id?: string;
					created_at?: string;
					entry_date?: string;
					id?: string;
					is_published?: boolean;
					lesson_content?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_journal_entries_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_journal_share_tokens: {
				Row: {
					access_count: number;
					class_id: string;
					created_at: string;
					created_by: string | null;
					expires_at: string | null;
					id: string;
					is_active: boolean;
					last_accessed_at: string | null;
					token: string;
				};
				ComputedFields: never;
				Insert: {
					access_count?: number;
					class_id: string;
					created_at?: string;
					created_by?: string | null;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token: string;
				};
				Update: {
					access_count?: number;
					class_id?: string;
					created_at?: string;
					created_by?: string | null;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_journal_share_tokens_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_journal_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'class_journal_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_journal_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			class_lessons: {
				Row: {
					class_id: string;
					created_at: string;
					during_holidays: boolean;
					end_time: string;
					id: string;
					lesson_date: string;
					original_date: string | null;
					original_start_time: string | null;
					series_id: string | null;
					start_time: string;
					status: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					during_holidays?: boolean;
					end_time: string;
					id?: string;
					lesson_date: string;
					original_date?: string | null;
					original_start_time?: string | null;
					series_id?: string | null;
					start_time: string;
					status?: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					during_holidays?: boolean;
					end_time?: string;
					id?: string;
					lesson_date?: string;
					original_date?: string | null;
					original_start_time?: string | null;
					series_id?: string | null;
					start_time?: string;
					status?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_lessons_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_members: {
				Row: {
					class_id: string;
					id: string;
					joined_at: string;
					left_at: string | null;
					status: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					id?: string;
					joined_at?: string;
					left_at?: string | null;
					status?: string;
					student_id: string;
				};
				Update: {
					class_id?: string;
					id?: string;
					joined_at?: string;
					left_at?: string | null;
					status?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_members_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'class_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'class_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			class_note_folders: {
				Row: {
					class_id: string;
					created_at: string;
					drive_folder_id: string;
					folder_name: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					drive_folder_id: string;
					folder_name: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					drive_folder_id?: string;
					folder_name?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_note_folders_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: true;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			class_note_hidden_files: {
				Row: {
					class_id: string;
					created_at: string;
					drive_file_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					drive_file_id: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					drive_file_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_note_hidden_files_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'class_note_folders';
						referencedColumns: ['class_id'];
					}
				];
			};
			class_schedules: {
				Row: {
					class_id: string;
					created_at: string;
					day_of_week: number;
					end_time: string;
					id: string;
					notes: string | null;
					period_number: number | null;
					room: string | null;
					start_time: string;
					subject: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					day_of_week: number;
					end_time: string;
					id?: string;
					notes?: string | null;
					period_number?: number | null;
					room?: string | null;
					start_time: string;
					subject?: string | null;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					day_of_week?: number;
					end_time?: string;
					id?: string;
					notes?: string | null;
					period_number?: number | null;
					room?: string | null;
					start_time?: string;
					subject?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'class_schedules_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			classes: {
				Row: {
					created_at: string;
					description: string | null;
					google_classroom_course_id: string | null;
					grade: string | null;
					id: string;
					is_active: boolean;
					join_code: string;
					name: string;
					registration_open: boolean;
					school_id: string | null;
					school_year_id: string | null;
					time_zone: string;
					tutor_config: Json | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					description?: string | null;
					google_classroom_course_id?: string | null;
					grade?: string | null;
					id?: string;
					is_active?: boolean;
					join_code: string;
					name: string;
					registration_open?: boolean;
					school_id?: string | null;
					school_year_id?: string | null;
					time_zone?: string;
					tutor_config?: Json | null;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					description?: string | null;
					google_classroom_course_id?: string | null;
					grade?: string | null;
					id?: string;
					is_active?: boolean;
					join_code?: string;
					name?: string;
					registration_open?: boolean;
					school_id?: string | null;
					school_year_id?: string | null;
					time_zone?: string;
					tutor_config?: Json | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'classes_google_classroom_course_id_fkey';
						columns: ['google_classroom_course_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_courses';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'classes_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'classes_school_year_id_fkey';
						columns: ['school_year_id'];
						isOneToOne: false;
						referencedRelation: 'school_years';
						referencedColumns: ['id'];
					}
				];
			};
			classification_nodes: {
				Row: {
					archived_at: string | null;
					created_at: string;
					id: string;
					kind: string;
					name: string;
					parent_id: string | null;
					position: number;
					translations: NonNullable<Json>;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					created_at?: string;
					id?: string;
					kind: string;
					name: string;
					parent_id?: string | null;
					position?: number;
					translations?: NonNullable<Json>;
					updated_at?: string;
				};
				Update: {
					archived_at?: string | null;
					created_at?: string;
					id?: string;
					kind?: string;
					name?: string;
					parent_id?: string | null;
					position?: number;
					translations?: NonNullable<Json>;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'classification_nodes_parent_id_fkey';
						columns: ['parent_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					}
				];
			};
			comptes_daily_wins: {
				Row: {
					created_at: string;
					played_on: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					played_on: string;
					student_id: string;
				};
				Update: {
					created_at?: string;
					played_on?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'comptes_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'comptes_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'comptes_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			construction_demo_scripts: {
				Row: {
					author_id: string;
					created_at: string | null;
					dsl_script: string;
					id: string;
					name: string;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					author_id: string;
					created_at?: string | null;
					dsl_script: string;
					id?: string;
					name: string;
					updated_at?: string | null;
				};
				Update: {
					author_id?: string;
					created_at?: string | null;
					dsl_script?: string;
					id?: string;
					name?: string;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'construction_demo_scripts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'construction_demo_scripts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'construction_demo_scripts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			constructions: {
				Row: {
					created_at: string | null;
					description: string | null;
					dsl_script: string | null;
					format: string;
					grade: string | null;
					group_label: string | null;
					id: string;
					is_public: boolean | null;
					rank: number | null;
					script: NonNullable<Json>;
					title: string;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					description?: string | null;
					dsl_script?: string | null;
					format?: string;
					grade?: string | null;
					group_label?: string | null;
					id?: string;
					is_public?: boolean | null;
					rank?: number | null;
					script: NonNullable<Json>;
					title: string;
					updated_at?: string | null;
				};
				Update: {
					created_at?: string | null;
					description?: string | null;
					dsl_script?: string | null;
					format?: string;
					grade?: string | null;
					group_label?: string | null;
					id?: string;
					is_public?: boolean | null;
					rank?: number | null;
					script?: NonNullable<Json>;
					title?: string;
					updated_at?: string | null;
				};
				Relationships: [];
			};
			conversation_participants: {
				Row: {
					conversation_id: string;
					id: string;
					is_archived: boolean | null;
					is_muted: boolean | null;
					joined_at: string | null;
					last_read_at: string | null;
					last_read_message_id: string | null;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					conversation_id: string;
					id?: string;
					is_archived?: boolean | null;
					is_muted?: boolean | null;
					joined_at?: string | null;
					last_read_at?: string | null;
					last_read_message_id?: string | null;
					user_id: string;
				};
				Update: {
					conversation_id?: string;
					id?: string;
					is_archived?: boolean | null;
					is_muted?: boolean | null;
					joined_at?: string | null;
					last_read_at?: string | null;
					last_read_message_id?: string | null;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'conversation_participants_conversation_id_fkey';
						columns: ['conversation_id'];
						isOneToOne: false;
						referencedRelation: 'conversations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversation_participants_conversation_id_fkey';
						columns: ['conversation_id'];
						isOneToOne: false;
						referencedRelation: 'user_conversations_view';
						referencedColumns: ['conversation_id'];
					},
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			conversations: {
				Row: {
					class_id: string | null;
					created_at: string | null;
					created_by: string | null;
					id: string;
					is_group: boolean | null;
					last_message_at: string | null;
					last_message_id: string | null;
					last_message_preview: string | null;
					name: string | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					id?: string;
					is_group?: boolean | null;
					last_message_at?: string | null;
					last_message_id?: string | null;
					last_message_preview?: string | null;
					name?: string | null;
					updated_at?: string | null;
				};
				Update: {
					class_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					id?: string;
					is_group?: boolean | null;
					last_message_at?: string | null;
					last_message_id?: string | null;
					last_message_preview?: string | null;
					name?: string | null;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'conversations_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'fk_conversations_last_message';
						columns: ['last_message_id'];
						isOneToOne: false;
						referencedRelation: 'messages';
						referencedColumns: ['id'];
					}
				];
			};
			coursework_categories: {
				Row: {
					class_id: string;
					color: string | null;
					created_at: string;
					created_by: string;
					display_order: number;
					icon: string | null;
					id: string;
					name: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					color?: string | null;
					created_at?: string;
					created_by: string;
					display_order?: number;
					icon?: string | null;
					id?: string;
					name: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					color?: string | null;
					created_at?: string;
					created_by?: string;
					display_order?: number;
					icon?: string | null;
					id?: string;
					name?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'coursework_categories_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'coursework_categories_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'coursework_categories_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'coursework_categories_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			coursework_materials: {
				Row: {
					coursework_id: string;
					created_at: string;
					file_name: string;
					file_url: string;
					google_file_id: string | null;
					id: string;
					material_type: string;
					mime_type: string | null;
					thumbnail_url: string | null;
					title: string | null;
				};
				ComputedFields: never;
				Insert: {
					coursework_id: string;
					created_at?: string;
					file_name: string;
					file_url: string;
					google_file_id?: string | null;
					id?: string;
					material_type: string;
					mime_type?: string | null;
					thumbnail_url?: string | null;
					title?: string | null;
				};
				Update: {
					coursework_id?: string;
					created_at?: string;
					file_name?: string;
					file_url?: string;
					google_file_id?: string | null;
					id?: string;
					material_type?: string;
					mime_type?: string | null;
					thumbnail_url?: string | null;
					title?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'coursework_materials_coursework_id_fkey';
						columns: ['coursework_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_coursework';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'coursework_materials_coursework_id_fkey';
						columns: ['coursework_id'];
						isOneToOne: false;
						referencedRelation: 'student_coursework_view';
						referencedColumns: ['coursework_id'];
					}
				];
			};
			curriculum_point_automatismes: {
				Row: {
					created_at: string;
					grade: string;
					point_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					grade: string;
					point_id: string;
				};
				Update: {
					created_at?: string;
					grade?: string;
					point_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'curriculum_point_automatismes_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					}
				];
			};
			curriculum_points: {
				Row: {
					archived_at: string | null;
					code: string;
					created_at: string;
					display_order: number;
					exigence: string;
					grade: string | null;
					id: string;
					kind: string;
					name: string;
					node_id: string;
					rang: number | null;
					regime_acquisition: string;
					rubrique: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					code: string;
					created_at?: string;
					display_order?: number;
					exigence?: string;
					grade?: string | null;
					id?: string;
					kind: string;
					name: string;
					node_id: string;
					rang?: number | null;
					regime_acquisition?: string;
					rubrique?: string | null;
					updated_at?: string;
				};
				Update: {
					archived_at?: string | null;
					code?: string;
					created_at?: string;
					display_order?: number;
					exigence?: string;
					grade?: string | null;
					id?: string;
					kind?: string;
					name?: string;
					node_id?: string;
					rang?: number | null;
					regime_acquisition?: string;
					rubrique?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'curriculum_points_node_id_fkey';
						columns: ['node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					}
				];
			};
			czar_battles: {
				Row: {
					class_id: string;
					created_at: string;
					duration_seconds: number;
					ends_at: string | null;
					finished_at: string | null;
					hits_per_student: number;
					hp: number | null;
					id: string;
					join_code: string;
					max_hp: number | null;
					outcome: string | null;
					question_count: number;
					series_id: string | null;
					started_at: string | null;
					status: string;
					teacher_id: string;
					title: string;
					wait_seconds: number;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					duration_seconds: number;
					ends_at?: string | null;
					finished_at?: string | null;
					hits_per_student: number;
					hp?: number | null;
					id?: string;
					join_code: string;
					max_hp?: number | null;
					outcome?: string | null;
					question_count: number;
					series_id?: string | null;
					started_at?: string | null;
					status?: string;
					teacher_id: string;
					title: string;
					wait_seconds?: number;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					duration_seconds?: number;
					ends_at?: string | null;
					finished_at?: string | null;
					hits_per_student?: number;
					hp?: number | null;
					id?: string;
					join_code?: string;
					max_hp?: number | null;
					outcome?: string | null;
					question_count?: number;
					series_id?: string | null;
					started_at?: string | null;
					status?: string;
					teacher_id?: string;
					title?: string;
					wait_seconds?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'czar_battles_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_battles_series_id_fkey';
						columns: ['series_id'];
						isOneToOne: false;
						referencedRelation: 'series';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_battles_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'czar_battles_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_battles_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			czar_fighters: {
				Row: {
					battle_id: string;
					hit_count: number;
					joined_at: string;
					next_position: number;
					student_id: string;
					waiting_until: string | null;
					wrong_count: number;
				};
				ComputedFields: never;
				Insert: {
					battle_id: string;
					hit_count?: number;
					joined_at?: string;
					next_position?: number;
					student_id: string;
					waiting_until?: string | null;
					wrong_count?: number;
				};
				Update: {
					battle_id?: string;
					hit_count?: number;
					joined_at?: string;
					next_position?: number;
					student_id?: string;
					waiting_until?: string | null;
					wrong_count?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'czar_fighters_battle_id_fkey';
						columns: ['battle_id'];
						isOneToOne: false;
						referencedRelation: 'czar_battles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_fighters_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'czar_fighters_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_fighters_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			czar_flags: {
				Row: {
					battle_id: string;
					created_at: string;
					question_position: number;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					battle_id: string;
					created_at?: string;
					question_position: number;
					student_id: string;
				};
				Update: {
					battle_id?: string;
					created_at?: string;
					question_position?: number;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'czar_flags_battle_id_fkey';
						columns: ['battle_id'];
						isOneToOne: false;
						referencedRelation: 'czar_battles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_flags_battle_id_question_position_fkey';
						columns: ['battle_id', 'question_position'];
						isOneToOne: false;
						referencedRelation: 'czar_questions';
						referencedColumns: ['battle_id', 'position'];
					},
					{
						foreignKeyName: 'czar_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'czar_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			czar_questions: {
				Row: {
					battle_id: string;
					bug_report_id: string | null;
					category_key: string;
					correct_count: number;
					instance: Json | null;
					position: number;
					seed: number;
					template_id: string;
					wrong_count: number;
				};
				ComputedFields: never;
				Insert: {
					battle_id: string;
					bug_report_id?: string | null;
					category_key: string;
					correct_count?: number;
					instance?: Json | null;
					position: number;
					seed: number;
					template_id: string;
					wrong_count?: number;
				};
				Update: {
					battle_id?: string;
					bug_report_id?: string | null;
					category_key?: string;
					correct_count?: number;
					instance?: Json | null;
					position?: number;
					seed?: number;
					template_id?: string;
					wrong_count?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'czar_questions_battle_id_fkey';
						columns: ['battle_id'];
						isOneToOne: false;
						referencedRelation: 'czar_battles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_questions_bug_report_id_fkey';
						columns: ['bug_report_id'];
						isOneToOne: false;
						referencedRelation: 'bug_reports';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'czar_questions_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			daily_game_rewards: {
				Row: {
					actual_reward: number;
					created_at: string;
					game_date: string;
					game_id: string;
					game_type: string;
					id: string;
					is_first_win_of_day: boolean;
					student_id: string;
					theoretical_reward: number;
					week_start: string;
				};
				ComputedFields: never;
				Insert: {
					actual_reward?: number;
					created_at?: string;
					game_date: string;
					game_id: string;
					game_type: string;
					id?: string;
					is_first_win_of_day?: boolean;
					student_id: string;
					theoretical_reward: number;
					week_start: string;
				};
				Update: {
					actual_reward?: number;
					created_at?: string;
					game_date?: string;
					game_id?: string;
					game_type?: string;
					id?: string;
					is_first_win_of_day?: boolean;
					student_id?: string;
					theoretical_reward?: number;
					week_start?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'daily_game_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'daily_game_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'daily_game_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			daily_summaries: {
				Row: {
					bonus_gained: number | null;
					bonus_used: number | null;
					class_id: string;
					created_at: string;
					gidouilles_gained: number | null;
					gidouilles_lost: number | null;
					id: string;
					sent_at: string | null;
					student_id: string;
					summary_date: string;
					updated_at: string;
					vip_cards_gained: number | null;
					vip_cards_used: number | null;
					warnings_issued: number | null;
					warnings_removed: number | null;
				};
				ComputedFields: never;
				Insert: {
					bonus_gained?: number | null;
					bonus_used?: number | null;
					class_id: string;
					created_at?: string;
					gidouilles_gained?: number | null;
					gidouilles_lost?: number | null;
					id?: string;
					sent_at?: string | null;
					student_id: string;
					summary_date: string;
					updated_at?: string;
					vip_cards_gained?: number | null;
					vip_cards_used?: number | null;
					warnings_issued?: number | null;
					warnings_removed?: number | null;
				};
				Update: {
					bonus_gained?: number | null;
					bonus_used?: number | null;
					class_id?: string;
					created_at?: string;
					gidouilles_gained?: number | null;
					gidouilles_lost?: number | null;
					id?: string;
					sent_at?: string | null;
					student_id?: string;
					summary_date?: string;
					updated_at?: string;
					vip_cards_gained?: number | null;
					vip_cards_used?: number | null;
					warnings_issued?: number | null;
					warnings_removed?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'daily_summaries_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'daily_summaries_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'daily_summaries_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'daily_summaries_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			dictionary_entries: {
				Row: {
					auto_link: boolean;
					created_at: string;
					definitions: Json | null;
					derived_from: string | null;
					exemples: Json | null;
					forms: string[];
					grade: string;
					hidden: boolean;
					history: string | null;
					id: string;
					image: string | null;
					position: number;
					see_also: Json | null;
					sense: string | null;
					shared_with: string[];
					slug: string;
					synonyms: string[];
					tags: string[];
					term: string;
					updated_at: string;
					updated_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					auto_link?: boolean;
					created_at?: string;
					definitions?: Json | null;
					derived_from?: string | null;
					exemples?: Json | null;
					forms?: string[];
					grade: string;
					hidden?: boolean;
					history?: string | null;
					id?: string;
					image?: string | null;
					position: number;
					see_also?: Json | null;
					sense?: string | null;
					shared_with?: string[];
					slug: string;
					synonyms?: string[];
					tags?: string[];
					term: string;
					updated_at?: string;
					updated_by?: string | null;
				};
				Update: {
					auto_link?: boolean;
					created_at?: string;
					definitions?: Json | null;
					derived_from?: string | null;
					exemples?: Json | null;
					forms?: string[];
					grade?: string;
					hidden?: boolean;
					history?: string | null;
					id?: string;
					image?: string | null;
					position?: number;
					see_also?: Json | null;
					sense?: string | null;
					shared_with?: string[];
					slug?: string;
					synonyms?: string[];
					tags?: string[];
					term?: string;
					updated_at?: string;
					updated_by?: string | null;
				};
				Relationships: [];
			};
			dictionary_entry_versions: {
				Row: {
					entry: NonNullable<Json>;
					entry_id: string;
					id: string;
					saved_at: string;
					saved_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					entry: NonNullable<Json>;
					entry_id: string;
					id?: string;
					saved_at?: string;
					saved_by?: string | null;
				};
				Update: {
					entry?: NonNullable<Json>;
					entry_id?: string;
					id?: string;
					saved_at?: string;
					saved_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'dictionary_entry_versions_entry_id_fkey';
						columns: ['entry_id'];
						isOneToOne: false;
						referencedRelation: 'dictionary_entries';
						referencedColumns: ['id'];
					}
				];
			};
			epures_daily_wins: {
				Row: {
					created_at: string;
					played_on: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					played_on: string;
					student_id: string;
				};
				Update: {
					created_at?: string;
					played_on?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'epures_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'epures_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'epures_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			error_logs: {
				Row: {
					browser_name: string | null;
					browser_version: string | null;
					column_number: number | null;
					context: Json | null;
					created_at: string;
					device_type: string | null;
					error_name: string | null;
					error_signature: string | null;
					error_type: string;
					file_path: string | null;
					id: string;
					line_number: number | null;
					message: string;
					os_name: string | null;
					request_body: Json | null;
					request_headers: Json | null;
					request_method: string | null;
					resolution_notes: string | null;
					resolved: boolean | null;
					resolved_at: string | null;
					resolved_by: string | null;
					response_time: number | null;
					session_id: string | null;
					severity: string;
					stack_trace: string | null;
					status_code: number | null;
					tags: string[] | null;
					url: string;
					user_agent: string | null;
					user_id: string | null;
					user_role: string | null;
					viewport_height: number | null;
					viewport_width: number | null;
				};
				ComputedFields: never;
				Insert: {
					browser_name?: string | null;
					browser_version?: string | null;
					column_number?: number | null;
					context?: Json | null;
					created_at?: string;
					device_type?: string | null;
					error_name?: string | null;
					error_signature?: string | null;
					error_type: string;
					file_path?: string | null;
					id?: string;
					line_number?: number | null;
					message: string;
					os_name?: string | null;
					request_body?: Json | null;
					request_headers?: Json | null;
					request_method?: string | null;
					resolution_notes?: string | null;
					resolved?: boolean | null;
					resolved_at?: string | null;
					resolved_by?: string | null;
					response_time?: number | null;
					session_id?: string | null;
					severity?: string;
					stack_trace?: string | null;
					status_code?: number | null;
					tags?: string[] | null;
					url: string;
					user_agent?: string | null;
					user_id?: string | null;
					user_role?: string | null;
					viewport_height?: number | null;
					viewport_width?: number | null;
				};
				Update: {
					browser_name?: string | null;
					browser_version?: string | null;
					column_number?: number | null;
					context?: Json | null;
					created_at?: string;
					device_type?: string | null;
					error_name?: string | null;
					error_signature?: string | null;
					error_type?: string;
					file_path?: string | null;
					id?: string;
					line_number?: number | null;
					message?: string;
					os_name?: string | null;
					request_body?: Json | null;
					request_headers?: Json | null;
					request_method?: string | null;
					resolution_notes?: string | null;
					resolved?: boolean | null;
					resolved_at?: string | null;
					resolved_by?: string | null;
					response_time?: number | null;
					session_id?: string | null;
					severity?: string;
					stack_trace?: string | null;
					status_code?: number | null;
					tags?: string[] | null;
					url?: string;
					user_agent?: string | null;
					user_id?: string | null;
					user_role?: string | null;
					viewport_height?: number | null;
					viewport_width?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'error_logs_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'error_logs_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'error_logs_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'error_logs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'error_logs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'error_logs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			error_occurrences: {
				Row: {
					created_at: string;
					error_signature: string;
					error_type: string;
					file_path: string | null;
					first_seen: string;
					id: string;
					is_resolved: boolean | null;
					last_error_log_id: string | null;
					last_seen: string;
					line_number: number | null;
					message: string;
					occurrence_count: number;
					severity: string;
					updated_at: string;
					url: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					error_signature: string;
					error_type: string;
					file_path?: string | null;
					first_seen?: string;
					id?: string;
					is_resolved?: boolean | null;
					last_error_log_id?: string | null;
					last_seen?: string;
					line_number?: number | null;
					message: string;
					occurrence_count?: number;
					severity: string;
					updated_at?: string;
					url?: string | null;
				};
				Update: {
					created_at?: string;
					error_signature?: string;
					error_type?: string;
					file_path?: string | null;
					first_seen?: string;
					id?: string;
					is_resolved?: boolean | null;
					last_error_log_id?: string | null;
					last_seen?: string;
					line_number?: number | null;
					message?: string;
					occurrence_count?: number;
					severity?: string;
					updated_at?: string;
					url?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'error_occurrences_last_error_log_id_fkey';
						columns: ['last_error_log_id'];
						isOneToOne: false;
						referencedRelation: 'error_logs';
						referencedColumns: ['id'];
					}
				];
			};
			evaluation_assignments: {
				Row: {
					assigned_at: string;
					assigned_by: string;
					class_id: string | null;
					evaluation_id: string;
					id: string;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by: string;
					class_id?: string | null;
					evaluation_id: string;
					id?: string;
					student_id?: string | null;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string;
					class_id?: string | null;
					evaluation_id?: string;
					id?: string;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'evaluation_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_evaluation_id_fkey';
						columns: ['evaluation_id'];
						isOneToOne: false;
						referencedRelation: 'evaluations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			evaluation_attempt_questions: {
				Row: {
					created_at: string;
					delay_seconds: number;
					instance: Json | null;
					position: number;
					seed: number;
					template_id: string;
					test_session_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					delay_seconds: number;
					instance?: Json | null;
					position: number;
					seed: number;
					template_id: string;
					test_session_id: string;
				};
				Update: {
					created_at?: string;
					delay_seconds?: number;
					instance?: Json | null;
					position?: number;
					seed?: number;
					template_id?: string;
					test_session_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'evaluation_attempt_questions_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_attempt_questions_test_session_id_fkey';
						columns: ['test_session_id'];
						isOneToOne: false;
						referencedRelation: 'test_sessions';
						referencedColumns: ['id'];
					}
				];
			};
			evaluation_task_perimeter: {
				Row: {
					observable_id: string;
					task_id: string;
				};
				ComputedFields: never;
				Insert: {
					observable_id: string;
					task_id: string;
				};
				Update: {
					observable_id?: string;
					task_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'evaluation_task_perimeter_observable_id_fkey';
						columns: ['observable_id'];
						isOneToOne: false;
						referencedRelation: 'observables';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_task_perimeter_task_id_fkey';
						columns: ['task_id'];
						isOneToOne: false;
						referencedRelation: 'evaluation_tasks';
						referencedColumns: ['id'];
					}
				];
			};
			evaluation_tasks: {
				Row: {
					class_id: string | null;
					created_at: string;
					description: string | null;
					evaluation_id: string | null;
					exercise_id: string | null;
					id: string;
					name: string;
					niveau_scolaire: string;
					task_date: string | null;
					updated_at: string;
					worksheet_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					created_at?: string;
					description?: string | null;
					evaluation_id?: string | null;
					exercise_id?: string | null;
					id?: string;
					name: string;
					niveau_scolaire: string;
					task_date?: string | null;
					updated_at?: string;
					worksheet_id?: string | null;
				};
				Update: {
					class_id?: string | null;
					created_at?: string;
					description?: string | null;
					evaluation_id?: string | null;
					exercise_id?: string | null;
					id?: string;
					name?: string;
					niveau_scolaire?: string;
					task_date?: string | null;
					updated_at?: string;
					worksheet_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'evaluation_tasks_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_tasks_evaluation_id_fkey';
						columns: ['evaluation_id'];
						isOneToOne: false;
						referencedRelation: 'evaluations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_tasks_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'evaluation_tasks_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluation_tasks_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			evaluations: {
				Row: {
					academic_period_id: string | null;
					created_at: string;
					created_by: string;
					deadline: string | null;
					form: string;
					id: string;
					legacy_assessment_id: string | null;
					max_attempts: number | null;
					series_id: string;
					shuffle_questions: boolean;
					status: string;
					time_limit: number | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					academic_period_id?: string | null;
					created_at?: string;
					created_by: string;
					deadline?: string | null;
					form: string;
					id?: string;
					legacy_assessment_id?: string | null;
					max_attempts?: number | null;
					series_id: string;
					shuffle_questions?: boolean;
					status?: string;
					time_limit?: number | null;
					updated_at?: string;
				};
				Update: {
					academic_period_id?: string | null;
					created_at?: string;
					created_by?: string;
					deadline?: string | null;
					form?: string;
					id?: string;
					legacy_assessment_id?: string | null;
					max_attempts?: number | null;
					series_id?: string;
					shuffle_questions?: boolean;
					status?: string;
					time_limit?: number | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'evaluations_academic_period_id_fkey';
						columns: ['academic_period_id'];
						isOneToOne: false;
						referencedRelation: 'academic_periods';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'evaluations_series_id_fkey';
						columns: ['series_id'];
						isOneToOne: false;
						referencedRelation: 'series';
						referencedColumns: ['id'];
					}
				];
			};
			exam_papers: {
				Row: {
					centre: string | null;
					created_at: string;
					day: number | null;
					id: string;
					month: number;
					source_type_id: string;
					variant: string | null;
					year: number;
					exam_paper_label: string | null;
				};
				ComputedFields: 'exam_paper_label';
				Insert: {
					centre?: string | null;
					created_at?: string;
					day?: number | null;
					id?: string;
					month: number;
					source_type_id: string;
					variant?: string | null;
					year: number;
				};
				Update: {
					centre?: string | null;
					created_at?: string;
					day?: number | null;
					id?: string;
					month?: number;
					source_type_id?: string;
					variant?: string | null;
					year?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'exam_papers_source_type_id_fkey';
						columns: ['source_type_id'];
						isOneToOne: false;
						referencedRelation: 'source_types';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_assignments: {
				Row: {
					assigned_at: string;
					assigned_by: string;
					assigned_to_type: string;
					class_id: string | null;
					exercise_id: string;
					id: string;
					is_active: boolean;
					notes: string | null;
					optional_deadline: string | null;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by: string;
					assigned_to_type: string;
					class_id?: string | null;
					exercise_id: string;
					id?: string;
					is_active?: boolean;
					notes?: string | null;
					optional_deadline?: string | null;
					student_id?: string | null;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string;
					assigned_to_type?: string;
					class_id?: string | null;
					exercise_id?: string;
					id?: string;
					is_active?: boolean;
					notes?: string | null;
					optional_deadline?: string | null;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_assignments_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_assignments_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			exercise_classifications: {
				Row: {
					created_at: string;
					exercise_id: string;
					node_id: string;
					position: number;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					exercise_id: string;
					node_id: string;
					position?: number;
				};
				Update: {
					created_at?: string;
					exercise_id?: string;
					node_id?: string;
					position?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_classifications_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_classifications_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_classifications_node_id_fkey';
						columns: ['node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_completions: {
				Row: {
					assignment_id: string | null;
					completed_at: string | null;
					created_at: string;
					exercise_id: string;
					id: string;
					last_viewed_at: string;
					student_id: string;
					view_count: number;
				};
				ComputedFields: never;
				Insert: {
					assignment_id?: string | null;
					completed_at?: string | null;
					created_at?: string;
					exercise_id: string;
					id?: string;
					last_viewed_at?: string;
					student_id: string;
					view_count?: number;
				};
				Update: {
					assignment_id?: string | null;
					completed_at?: string | null;
					created_at?: string;
					exercise_id?: string;
					id?: string;
					last_viewed_at?: string;
					student_id?: string;
					view_count?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_completions_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_completions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_completions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			exercise_curriculum_points: {
				Row: {
					created_at: string;
					exercise_id: string;
					point_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					exercise_id: string;
					point_id: string;
				};
				Update: {
					created_at?: string;
					exercise_id?: string;
					point_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_curriculum_points_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_curriculum_points_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_curriculum_points_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_favorites: {
				Row: {
					created_at: string;
					exercise_id: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					exercise_id: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					exercise_id?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_favorites_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_favorites_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			exercise_off_programme_notes: {
				Row: {
					exercise_id: string;
					note: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					exercise_id: string;
					note: string;
					updated_at?: string;
				};
				Update: {
					exercise_id?: string;
					note?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_off_programme_notes_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: true;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_off_programme_notes_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: true;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_share_tokens: {
				Row: {
					access_count: number;
					created_at: string;
					created_by: string;
					exercise_id: string;
					expires_at: string | null;
					id: string;
					is_active: boolean;
					last_accessed_at: string | null;
					token: string;
				};
				ComputedFields: never;
				Insert: {
					access_count?: number;
					created_at?: string;
					created_by: string;
					exercise_id: string;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token: string;
				};
				Update: {
					access_count?: number;
					created_at?: string;
					created_by?: string;
					exercise_id?: string;
					expires_at?: string | null;
					id?: string;
					is_active?: boolean;
					last_accessed_at?: string | null;
					token?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_share_tokens_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_share_tokens_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_share_tokens_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_templates: {
				Row: {
					created_at: string;
					created_by: string | null;
					description: string | null;
					id: string;
					is_system: boolean;
					template_data: NonNullable<Json>;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					id?: string;
					is_system?: boolean;
					template_data: NonNullable<Json>;
					title: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					id?: string;
					is_system?: boolean;
					template_data?: NonNullable<Json>;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			exercise_theme_groups: {
				Row: {
					created_at: string;
					id: string;
					key: string;
					name: string;
					position: number;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					key: string;
					name: string;
					position: number;
				};
				Update: {
					created_at?: string;
					id?: string;
					key?: string;
					name?: string;
					position?: number;
				};
				Relationships: [];
			};
			exercise_theme_links: {
				Row: {
					created_at: string;
					exercise_id: string;
					theme_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					exercise_id: string;
					theme_id: string;
				};
				Update: {
					created_at?: string;
					exercise_id?: string;
					theme_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_theme_links_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_theme_links_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_theme_links_theme_id_fkey';
						columns: ['theme_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_themes';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_theme_nodes: {
				Row: {
					node_id: string;
					theme_id: string;
				};
				ComputedFields: never;
				Insert: {
					node_id: string;
					theme_id: string;
				};
				Update: {
					node_id?: string;
					theme_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_theme_nodes_node_id_fkey';
						columns: ['node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_theme_nodes_theme_id_fkey';
						columns: ['theme_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_themes';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_themes: {
				Row: {
					archived_at: string | null;
					created_at: string;
					group_id: string;
					id: string;
					key: string;
					name: string;
					position: number;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					created_at?: string;
					group_id: string;
					id?: string;
					key: string;
					name: string;
					position: number;
				};
				Update: {
					archived_at?: string | null;
					created_at?: string;
					group_id?: string;
					id?: string;
					key?: string;
					name?: string;
					position?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_themes_group_id_fkey';
						columns: ['group_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_theme_groups';
						referencedColumns: ['id'];
					}
				];
			};
			exercise_versions: {
				Row: {
					created_at: string;
					created_by: string;
					exercise_id: string;
					generic_functions: string[] | null;
					id: string;
					note: string | null;
					number: number;
					shared: Json | null;
					updated_at: string;
					variations: Json | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by: string;
					exercise_id: string;
					generic_functions?: string[] | null;
					id?: string;
					note?: string | null;
					number: number;
					shared?: Json | null;
					updated_at?: string;
					variations?: Json | null;
				};
				Update: {
					created_at?: string;
					created_by?: string;
					exercise_id?: string;
					generic_functions?: string[] | null;
					id?: string;
					note?: string | null;
					number?: number;
					shared?: Json | null;
					updated_at?: string;
					variations?: Json | null;
				};
				Relationships: [
					{
						foreignKeyName: 'exercise_versions_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_versions_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercise_versions_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercise_versions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'exercise_versions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					}
				];
			};
			exercises: {
				Row: {
					category: string;
					created_at: string;
					created_by: string;
					distribution_mode: string;
					exam_exercise_number: number | null;
					exam_paper_id: string | null;
					extra_grades: string[];
					format: string;
					id: string;
					is_public: boolean;
					off_programme: boolean;
					resources: Json | null;
					search_indexed: boolean;
					search_text: string | null;
					slug: string | null;
					source: string | null;
					source_type_id: string | null;
					title: string | null;
					translations: Json | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					category: string;
					created_at?: string;
					created_by: string;
					distribution_mode?: string;
					exam_exercise_number?: number | null;
					exam_paper_id?: string | null;
					extra_grades?: string[];
					format?: string;
					id?: string;
					is_public?: boolean;
					off_programme?: boolean;
					resources?: Json | null;
					search_indexed?: boolean;
					search_text?: never;
					slug?: string | null;
					source?: string | null;
					source_type_id?: string | null;
					title?: string | null;
					translations?: Json | null;
					updated_at?: string;
				};
				Update: {
					category?: string;
					created_at?: string;
					created_by?: string;
					distribution_mode?: string;
					exam_exercise_number?: number | null;
					exam_paper_id?: string | null;
					extra_grades?: string[];
					format?: string;
					id?: string;
					is_public?: boolean;
					off_programme?: boolean;
					resources?: Json | null;
					search_indexed?: boolean;
					search_text?: never;
					slug?: string | null;
					source?: string | null;
					source_type_id?: string | null;
					title?: string | null;
					translations?: Json | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'exercises_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercises_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercises_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'exercises_exam_paper_id_fkey';
						columns: ['exam_paper_id'];
						isOneToOne: false;
						referencedRelation: 'exam_papers';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'exercises_source_type_id_fkey';
						columns: ['source_type_id'];
						isOneToOne: false;
						referencedRelation: 'source_types';
						referencedColumns: ['id'];
					}
				];
			};
			friendships: {
				Row: {
					addressee_id: string;
					created_at: string;
					friendship_type: string;
					id: string;
					requester_id: string;
					status: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					addressee_id: string;
					created_at?: string;
					friendship_type?: string;
					id?: string;
					requester_id: string;
					status: string;
					updated_at?: string;
				};
				Update: {
					addressee_id?: string;
					created_at?: string;
					friendship_type?: string;
					id?: string;
					requester_id?: string;
					status?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'friendships_addressee_id_fkey';
						columns: ['addressee_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'friendships_addressee_id_fkey';
						columns: ['addressee_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'friendships_addressee_id_fkey';
						columns: ['addressee_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'friendships_requester_id_fkey';
						columns: ['requester_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'friendships_requester_id_fkey';
						columns: ['requester_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'friendships_requester_id_fkey';
						columns: ['requester_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_2048_scores: {
				Row: {
					best_score: number;
					created_at: string;
					games_played: number;
					id: string;
					tiles_2048_reached: number;
					tiles_4096_reached: number;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					best_score?: number;
					created_at?: string;
					games_played?: number;
					id?: string;
					tiles_2048_reached?: number;
					tiles_4096_reached?: number;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					best_score?: number;
					created_at?: string;
					games_played?: number;
					id?: string;
					tiles_2048_reached?: number;
					tiles_4096_reached?: number;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [];
			};
			game_achievements: {
				Row: {
					category: string;
					created_at: string;
					description: string;
					element: string | null;
					gidouilles_reward: number;
					icon_url: string;
					id: string;
					name: string;
					prestige_reward: number;
					requirement_type: string;
					requirement_value: number;
					slug: string;
				};
				ComputedFields: never;
				Insert: {
					category: string;
					created_at?: string;
					description: string;
					element?: string | null;
					gidouilles_reward?: number;
					icon_url: string;
					id?: string;
					name: string;
					prestige_reward?: number;
					requirement_type: string;
					requirement_value: number;
					slug: string;
				};
				Update: {
					category?: string;
					created_at?: string;
					description?: string;
					element?: string | null;
					gidouilles_reward?: number;
					icon_url?: string;
					id?: string;
					name?: string;
					prestige_reward?: number;
					requirement_type?: string;
					requirement_value?: number;
					slug?: string;
				};
				Relationships: [];
			};
			game_challenge_attempts: {
				Row: {
					answer_given: NonNullable<Json>;
					attempted_at: string;
					challenge_id: string;
					challenge_instance: NonNullable<Json>;
					combat_id: string | null;
					correct_answer: NonNullable<Json>;
					id: string;
					success: boolean;
					time_taken: number;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					answer_given: NonNullable<Json>;
					attempted_at?: string;
					challenge_id: string;
					challenge_instance: NonNullable<Json>;
					combat_id?: string | null;
					correct_answer: NonNullable<Json>;
					id?: string;
					success: boolean;
					time_taken: number;
					user_id: string;
				};
				Update: {
					answer_given?: NonNullable<Json>;
					attempted_at?: string;
					challenge_id?: string;
					challenge_instance?: NonNullable<Json>;
					combat_id?: string | null;
					correct_answer?: NonNullable<Json>;
					id?: string;
					success?: boolean;
					time_taken?: number;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_challenge_attempts_challenge_id_fkey';
						columns: ['challenge_id'];
						isOneToOne: false;
						referencedRelation: 'game_challenges';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_challenge_attempts_combat_id_fkey';
						columns: ['combat_id'];
						isOneToOne: false;
						referencedRelation: 'game_combats';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_challenge_attempts_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_challenge_attempts_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_challenge_attempts_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_challenges: {
				Row: {
					answer: NonNullable<Json>;
					avg_time_taken: number | null;
					category: string;
					challenge_type: number;
					created_at: string;
					created_by: string | null;
					difficulty: number;
					element: string;
					hint: string | null;
					id: string;
					is_active: boolean;
					question: string;
					show_answer: Json | null;
					slug: string;
					timer: number;
					times_attempted: number;
					times_succeeded: number;
					updated_at: string;
					variables: NonNullable<Json>;
					view_config: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					answer: NonNullable<Json>;
					avg_time_taken?: number | null;
					category: string;
					challenge_type: number;
					created_at?: string;
					created_by?: string | null;
					difficulty: number;
					element: string;
					hint?: string | null;
					id?: string;
					is_active?: boolean;
					question: string;
					show_answer?: Json | null;
					slug: string;
					timer: number;
					times_attempted?: number;
					times_succeeded?: number;
					updated_at?: string;
					variables?: NonNullable<Json>;
					view_config?: NonNullable<Json>;
				};
				Update: {
					answer?: NonNullable<Json>;
					avg_time_taken?: number | null;
					category?: string;
					challenge_type?: number;
					created_at?: string;
					created_by?: string | null;
					difficulty?: number;
					element?: string;
					hint?: string | null;
					id?: string;
					is_active?: boolean;
					question?: string;
					show_answer?: Json | null;
					slug?: string;
					timer?: number;
					times_attempted?: number;
					times_succeeded?: number;
					updated_at?: string;
					variables?: NonNullable<Json>;
					view_config?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'game_challenges_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_challenges_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_challenges_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_class_settings: {
				Row: {
					base_difficulty: number;
					challenge_timer_multiplier: number;
					class_id: string;
					created_at: string;
					gidouilles_multiplier: number;
					id: string;
					leaderboard_enabled: boolean;
					multiplayer_enabled: boolean;
					updated_at: string;
					xp_multiplier: number;
				};
				ComputedFields: never;
				Insert: {
					base_difficulty?: number;
					challenge_timer_multiplier?: number;
					class_id: string;
					created_at?: string;
					gidouilles_multiplier?: number;
					id?: string;
					leaderboard_enabled?: boolean;
					multiplayer_enabled?: boolean;
					updated_at?: string;
					xp_multiplier?: number;
				};
				Update: {
					base_difficulty?: number;
					challenge_timer_multiplier?: number;
					class_id?: string;
					created_at?: string;
					gidouilles_multiplier?: number;
					id?: string;
					leaderboard_enabled?: boolean;
					multiplayer_enabled?: boolean;
					updated_at?: string;
					xp_multiplier?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'game_class_settings_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: true;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			game_combats: {
				Row: {
					combat_flow: NonNullable<Json>;
					completed_at: string | null;
					created_at: string;
					current_round: number;
					current_turn: number;
					id: string;
					invited_player_ids: string[];
					monster_endurance_remaining: number | null;
					monster_id: string;
					monster_snapshot: NonNullable<Json>;
					organizer_id: string;
					outcome: string | null;
					player_snapshots: NonNullable<Json>;
					prestige_gained: number | null;
					pyrs_gained: Json | null;
					ready_player_ids: string[];
					started_at: string | null;
					status: string;
					turn_order: NonNullable<Json>;
					updated_at: string;
					xp_gained: number | null;
				};
				ComputedFields: never;
				Insert: {
					combat_flow?: NonNullable<Json>;
					completed_at?: string | null;
					created_at?: string;
					current_round?: number;
					current_turn?: number;
					id?: string;
					invited_player_ids?: string[];
					monster_endurance_remaining?: number | null;
					monster_id: string;
					monster_snapshot?: NonNullable<Json>;
					organizer_id: string;
					outcome?: string | null;
					player_snapshots?: NonNullable<Json>;
					prestige_gained?: number | null;
					pyrs_gained?: Json | null;
					ready_player_ids?: string[];
					started_at?: string | null;
					status?: string;
					turn_order?: NonNullable<Json>;
					updated_at?: string;
					xp_gained?: number | null;
				};
				Update: {
					combat_flow?: NonNullable<Json>;
					completed_at?: string | null;
					created_at?: string;
					current_round?: number;
					current_turn?: number;
					id?: string;
					invited_player_ids?: string[];
					monster_endurance_remaining?: number | null;
					monster_id?: string;
					monster_snapshot?: NonNullable<Json>;
					organizer_id?: string;
					outcome?: string | null;
					player_snapshots?: NonNullable<Json>;
					prestige_gained?: number | null;
					pyrs_gained?: Json | null;
					ready_player_ids?: string[];
					started_at?: string | null;
					status?: string;
					turn_order?: NonNullable<Json>;
					updated_at?: string;
					xp_gained?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'game_combats_monster_id_fkey';
						columns: ['monster_id'];
						isOneToOne: false;
						referencedRelation: 'game_monsters';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_combats_organizer_id_fkey';
						columns: ['organizer_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_combats_organizer_id_fkey';
						columns: ['organizer_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_combats_organizer_id_fkey';
						columns: ['organizer_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_leaderboards: {
				Row: {
					challenges_completed: number;
					combats_won: number;
					created_at: string;
					id: string;
					prestige_earned: number;
					rank: number | null;
					season_identifier: string;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					challenges_completed?: number;
					combats_won?: number;
					created_at?: string;
					id?: string;
					prestige_earned?: number;
					rank?: number | null;
					season_identifier: string;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					challenges_completed?: number;
					combats_won?: number;
					created_at?: string;
					id?: string;
					prestige_earned?: number;
					rank?: number | null;
					season_identifier?: string;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_leaderboards_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_leaderboards_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_leaderboards_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_monsters: {
				Row: {
					attack_coefficient: number;
					category: string;
					created_at: string;
					defeated_at: string | null;
					defeated_by: string | null;
					element: string;
					id: string;
					img_head_url: string;
					img_url: string;
					is_dead: boolean;
					level: number;
					max_endurance: number;
					name: string;
					position: string | null;
					spawned_at: string;
					spawned_by: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					attack_coefficient: number;
					category: string;
					created_at?: string;
					defeated_at?: string | null;
					defeated_by?: string | null;
					element: string;
					id?: string;
					img_head_url: string;
					img_url: string;
					is_dead?: boolean;
					level: number;
					max_endurance: number;
					name: string;
					position?: string | null;
					spawned_at?: string;
					spawned_by?: string | null;
					updated_at?: string;
				};
				Update: {
					attack_coefficient?: number;
					category?: string;
					created_at?: string;
					defeated_at?: string | null;
					defeated_by?: string | null;
					element?: string;
					id?: string;
					img_head_url?: string;
					img_url?: string;
					is_dead?: boolean;
					level?: number;
					max_endurance?: number;
					name?: string;
					position?: string | null;
					spawned_at?: string;
					spawned_by?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_monsters_defeated_by_fkey';
						columns: ['defeated_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_monsters_defeated_by_fkey';
						columns: ['defeated_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_monsters_defeated_by_fkey';
						columns: ['defeated_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_monsters_spawned_by_fkey';
						columns: ['spawned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_monsters_spawned_by_fkey';
						columns: ['spawned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_monsters_spawned_by_fkey';
						columns: ['spawned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_player_achievements: {
				Row: {
					achievement_id: string;
					completed: boolean;
					completed_at: string | null;
					created_at: string;
					id: string;
					progress: number;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					achievement_id: string;
					completed?: boolean;
					completed_at?: string | null;
					created_at?: string;
					id?: string;
					progress?: number;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					achievement_id?: string;
					completed?: boolean;
					completed_at?: string | null;
					created_at?: string;
					id?: string;
					progress?: number;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_player_achievements_achievement_id_fkey';
						columns: ['achievement_id'];
						isOneToOne: false;
						referencedRelation: 'game_achievements';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_player_achievements_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_player_achievements_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_player_achievements_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_players: {
				Row: {
					combats_lost: number;
					combats_won: number;
					created_at: string;
					help_bubbles_enabled: boolean;
					help_bubbles_seen: string[];
					id: string;
					last_played_at: string | null;
					level: number;
					music_settings: NonNullable<Json>;
					prestige: number;
					pyrs_earth: number;
					pyrs_earth_spent: number;
					pyrs_fire: number;
					pyrs_fire_spent: number;
					pyrs_water: number;
					pyrs_water_spent: number;
					pyrs_wind: number;
					pyrs_wind_spent: number;
					total_combats: number;
					tutorial_completed_at: string | null;
					tutorial_stage: string;
					updated_at: string;
					user_id: string;
					xp: number;
				};
				ComputedFields: never;
				Insert: {
					combats_lost?: number;
					combats_won?: number;
					created_at?: string;
					help_bubbles_enabled?: boolean;
					help_bubbles_seen?: string[];
					id?: string;
					last_played_at?: string | null;
					level?: number;
					music_settings?: NonNullable<Json>;
					prestige?: number;
					pyrs_earth?: number;
					pyrs_earth_spent?: number;
					pyrs_fire?: number;
					pyrs_fire_spent?: number;
					pyrs_water?: number;
					pyrs_water_spent?: number;
					pyrs_wind?: number;
					pyrs_wind_spent?: number;
					total_combats?: number;
					tutorial_completed_at?: string | null;
					tutorial_stage?: string;
					updated_at?: string;
					user_id: string;
					xp?: number;
				};
				Update: {
					combats_lost?: number;
					combats_won?: number;
					created_at?: string;
					help_bubbles_enabled?: boolean;
					help_bubbles_seen?: string[];
					id?: string;
					last_played_at?: string | null;
					level?: number;
					music_settings?: NonNullable<Json>;
					prestige?: number;
					pyrs_earth?: number;
					pyrs_earth_spent?: number;
					pyrs_fire?: number;
					pyrs_fire_spent?: number;
					pyrs_water?: number;
					pyrs_water_spent?: number;
					pyrs_wind?: number;
					pyrs_wind_spent?: number;
					total_combats?: number;
					tutorial_completed_at?: string | null;
					tutorial_stage?: string;
					updated_at?: string;
					user_id?: string;
					xp?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'game_players_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_players_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_players_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_spell_decks: {
				Row: {
					created_at: string;
					deck_name: string;
					id: string;
					is_active: boolean;
					spell_ids: string[];
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					deck_name: string;
					id?: string;
					is_active?: boolean;
					spell_ids: string[];
					updated_at?: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					deck_name?: string;
					id?: string;
					is_active?: boolean;
					spell_ids?: string[];
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_spell_decks_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_spell_decks_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_spell_decks_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_spells: {
				Row: {
					created_at: string;
					element: string;
					id: string;
					last_upgraded_at: string | null;
					level: number;
					power: number;
					spell_num: number;
					type: string;
					unlocked_at: string;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					element: string;
					id?: string;
					last_upgraded_at?: string | null;
					level?: number;
					power: number;
					spell_num: number;
					type: string;
					unlocked_at?: string;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					element?: string;
					id?: string;
					last_upgraded_at?: string | null;
					level?: number;
					power?: number;
					spell_num?: number;
					type?: string;
					unlocked_at?: string;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_spells_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'game_spells_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'game_spells_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			game_timeslots: {
				Row: {
					challenge_ids: string[];
					class_id: string;
					created_at: string;
					difficulty: number;
					ends_at: string;
					id: string;
					is_active: boolean;
					name: string;
					starts_at: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					challenge_ids: string[];
					class_id: string;
					created_at?: string;
					difficulty: number;
					ends_at: string;
					id?: string;
					is_active?: boolean;
					name: string;
					starts_at: string;
					updated_at?: string;
				};
				Update: {
					challenge_ids?: string[];
					class_id?: string;
					created_at?: string;
					difficulty?: number;
					ends_at?: string;
					id?: string;
					is_active?: boolean;
					name?: string;
					starts_at?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'game_timeslots_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			geometry_figures: {
				Row: {
					author_id: string;
					created_at: string;
					description: string | null;
					dsl_script: string;
					grades: string[];
					id: string;
					is_public: boolean;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					author_id?: string;
					created_at?: string;
					description?: string | null;
					dsl_script: string;
					grades?: string[];
					id?: string;
					is_public?: boolean;
					title: string;
					updated_at?: string;
				};
				Update: {
					author_id?: string;
					created_at?: string;
					description?: string | null;
					dsl_script?: string;
					grades?: string[];
					id?: string;
					is_public?: boolean;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'geometry_figures_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'geometry_figures_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'geometry_figures_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			gidouilles_activity: {
				Row: {
					class_id: string | null;
					counterpart_id: string | null;
					created_at: string;
					created_by: string | null;
					delta: number;
					id: string;
					reason: string | null;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					counterpart_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					delta: number;
					id?: string;
					reason?: string | null;
					student_id: string;
				};
				Update: {
					class_id?: string | null;
					counterpart_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					delta?: number;
					id?: string;
					reason?: string | null;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'gidouilles_activity_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'gidouilles_activity_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'gidouilles_activity_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'gidouilles_history_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'gidouilles_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'gidouilles_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'gidouilles_history_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'gidouilles_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'gidouilles_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'gidouilles_history_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			google_classroom_courses: {
				Row: {
					alternate_link: string | null;
					course_state: string;
					created_at: string;
					description_heading: string | null;
					enrollment_code: string | null;
					google_course_id: string;
					id: string;
					last_synced_at: string;
					name: string;
					room: string | null;
					section: string | null;
					teacher_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					alternate_link?: string | null;
					course_state?: string;
					created_at?: string;
					description_heading?: string | null;
					enrollment_code?: string | null;
					google_course_id: string;
					id?: string;
					last_synced_at?: string;
					name: string;
					room?: string | null;
					section?: string | null;
					teacher_id: string;
					updated_at?: string;
				};
				Update: {
					alternate_link?: string | null;
					course_state?: string;
					created_at?: string;
					description_heading?: string | null;
					enrollment_code?: string | null;
					google_course_id?: string;
					id?: string;
					last_synced_at?: string;
					name?: string;
					room?: string | null;
					section?: string | null;
					teacher_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'google_classroom_courses_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'google_classroom_courses_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'google_classroom_courses_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			google_classroom_coursework: {
				Row: {
					alternate_link: string | null;
					coursework_type: string;
					created_at: string;
					created_time: string;
					description: string | null;
					due_date: string | null;
					due_time: string | null;
					google_course_id: string;
					google_coursework_id: string;
					id: string;
					last_synced_at: string;
					max_points: number | null;
					state: string;
					title: string;
					topic_id: string | null;
					updated_at: string;
					updated_time: string;
					work_type: string;
				};
				ComputedFields: never;
				Insert: {
					alternate_link?: string | null;
					coursework_type: string;
					created_at?: string;
					created_time: string;
					description?: string | null;
					due_date?: string | null;
					due_time?: string | null;
					google_course_id: string;
					google_coursework_id: string;
					id?: string;
					last_synced_at?: string;
					max_points?: number | null;
					state: string;
					title: string;
					topic_id?: string | null;
					updated_at?: string;
					updated_time: string;
					work_type?: string;
				};
				Update: {
					alternate_link?: string | null;
					coursework_type?: string;
					created_at?: string;
					created_time?: string;
					description?: string | null;
					due_date?: string | null;
					due_time?: string | null;
					google_course_id?: string;
					google_coursework_id?: string;
					id?: string;
					last_synced_at?: string;
					max_points?: number | null;
					state?: string;
					title?: string;
					topic_id?: string | null;
					updated_at?: string;
					updated_time?: string;
					work_type?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'google_classroom_coursework_google_course_id_fkey';
						columns: ['google_course_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_courses';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'google_classroom_coursework_topic_id_fkey';
						columns: ['topic_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_topics';
						referencedColumns: ['id'];
					}
				];
			};
			google_classroom_material_attachments: {
				Row: {
					created_at: string;
					file_name: string;
					file_url: string;
					google_file_id: string | null;
					google_material_id: string;
					id: string;
					material_type: string;
					mime_type: string | null;
					thumbnail_url: string | null;
					title: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					file_name: string;
					file_url: string;
					google_file_id?: string | null;
					google_material_id: string;
					id?: string;
					material_type: string;
					mime_type?: string | null;
					thumbnail_url?: string | null;
					title?: string | null;
				};
				Update: {
					created_at?: string;
					file_name?: string;
					file_url?: string;
					google_file_id?: string | null;
					google_material_id?: string;
					id?: string;
					material_type?: string;
					mime_type?: string | null;
					thumbnail_url?: string | null;
					title?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'google_classroom_material_attachments_google_material_id_fkey';
						columns: ['google_material_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_materials';
						referencedColumns: ['id'];
					}
				];
			};
			google_classroom_materials: {
				Row: {
					alternate_link: string | null;
					created_at: string;
					created_time: string;
					description: string | null;
					google_course_id: string;
					google_material_id: string;
					id: string;
					last_synced_at: string;
					state: string;
					title: string;
					topic_id: string | null;
					updated_at: string;
					updated_time: string;
				};
				ComputedFields: never;
				Insert: {
					alternate_link?: string | null;
					created_at?: string;
					created_time: string;
					description?: string | null;
					google_course_id: string;
					google_material_id: string;
					id?: string;
					last_synced_at?: string;
					state: string;
					title: string;
					topic_id?: string | null;
					updated_at?: string;
					updated_time: string;
				};
				Update: {
					alternate_link?: string | null;
					created_at?: string;
					created_time?: string;
					description?: string | null;
					google_course_id?: string;
					google_material_id?: string;
					id?: string;
					last_synced_at?: string;
					state?: string;
					title?: string;
					topic_id?: string | null;
					updated_at?: string;
					updated_time?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'google_classroom_materials_google_course_id_fkey';
						columns: ['google_course_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_courses';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'google_classroom_materials_topic_id_fkey';
						columns: ['topic_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_topics';
						referencedColumns: ['id'];
					}
				];
			};
			google_classroom_topics: {
				Row: {
					created_at: string;
					google_course_id: string;
					google_topic_id: string;
					id: string;
					last_synced_at: string;
					name: string;
					updated_at: string;
					updated_time: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					google_course_id: string;
					google_topic_id: string;
					id?: string;
					last_synced_at?: string;
					name: string;
					updated_at?: string;
					updated_time: string;
				};
				Update: {
					created_at?: string;
					google_course_id?: string;
					google_topic_id?: string;
					id?: string;
					last_synced_at?: string;
					name?: string;
					updated_at?: string;
					updated_time?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'google_classroom_topics_google_course_id_fkey';
						columns: ['google_course_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_courses';
						referencedColumns: ['id'];
					}
				];
			};
			google_integrations: {
				Row: {
					access_token: string;
					created_at: string;
					google_email: string;
					id: string;
					last_sync_at: string | null;
					refresh_token: string;
					scopes: string[];
					teacher_id: string;
					token_expiry: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					access_token: string;
					created_at?: string;
					google_email: string;
					id?: string;
					last_sync_at?: string | null;
					refresh_token: string;
					scopes?: string[];
					teacher_id: string;
					token_expiry: string;
					updated_at?: string;
				};
				Update: {
					access_token?: string;
					created_at?: string;
					google_email?: string;
					id?: string;
					last_sync_at?: string | null;
					refresh_token?: string;
					scopes?: string[];
					teacher_id?: string;
					token_expiry?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'google_integrations_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'google_integrations_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'google_integrations_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			grade_predecessors: {
				Row: {
					created_at: string;
					grade: string;
					previous_grade: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					grade: string;
					previous_grade: string;
				};
				Update: {
					created_at?: string;
					grade?: string;
					previous_grade?: string;
				};
				Relationships: [];
			};
			grand_prix_flags: {
				Row: {
					created_at: string;
					question_position: number;
					race_id: string;
					student_id: string;
					teacher_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					question_position: number;
					race_id: string;
					student_id: string;
					teacher_id: string;
				};
				Update: {
					created_at?: string;
					question_position?: number;
					race_id?: string;
					student_id?: string;
					teacher_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'grand_prix_flags_race_id_question_position_fkey';
						columns: ['race_id', 'question_position'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_questions';
						referencedColumns: ['race_id', 'position'];
					},
					{
						foreignKeyName: 'grand_prix_flags_race_id_teacher_id_fkey';
						columns: ['race_id', 'teacher_id'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_races';
						referencedColumns: ['id', 'teacher_id'];
					},
					{
						foreignKeyName: 'grand_prix_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'grand_prix_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			grand_prix_questions: {
				Row: {
					bug_report_id: string | null;
					category_key: string;
					correct_count: number;
					instance: Json | null;
					position: number;
					race_id: string;
					seed: number;
					template_id: string;
					wrong_count: number;
				};
				ComputedFields: never;
				Insert: {
					bug_report_id?: string | null;
					category_key: string;
					correct_count?: number;
					instance?: Json | null;
					position: number;
					race_id: string;
					seed: number;
					template_id: string;
					wrong_count?: number;
				};
				Update: {
					bug_report_id?: string | null;
					category_key?: string;
					correct_count?: number;
					instance?: Json | null;
					position?: number;
					race_id?: string;
					seed?: number;
					template_id?: string;
					wrong_count?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'grand_prix_questions_bug_report_id_fkey';
						columns: ['bug_report_id'];
						isOneToOne: false;
						referencedRelation: 'bug_reports';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_questions_race_id_fkey';
						columns: ['race_id'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_races';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_questions_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			grand_prix_races: {
				Row: {
					class_id: string;
					created_at: string;
					finished_at: string | null;
					format: string;
					id: string;
					join_code: string;
					question_count: number;
					series_id: string | null;
					started_at: string | null;
					status: string;
					strides_per_rider: number;
					stumble_seconds: number;
					teacher_id: string;
					team_count: number;
					title: string;
					winner_team: number | null;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					finished_at?: string | null;
					format?: string;
					id?: string;
					join_code: string;
					question_count: number;
					series_id?: string | null;
					started_at?: string | null;
					status?: string;
					strides_per_rider: number;
					stumble_seconds?: number;
					teacher_id: string;
					team_count: number;
					title: string;
					winner_team?: number | null;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					finished_at?: string | null;
					format?: string;
					id?: string;
					join_code?: string;
					question_count?: number;
					series_id?: string | null;
					started_at?: string | null;
					status?: string;
					strides_per_rider?: number;
					stumble_seconds?: number;
					teacher_id?: string;
					team_count?: number;
					title?: string;
					winner_team?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'grand_prix_races_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_races_series_id_fkey';
						columns: ['series_id'];
						isOneToOne: false;
						referencedRelation: 'series';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_races_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'grand_prix_races_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_races_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			grand_prix_riders: {
				Row: {
					correct_count: number;
					joined_at: string;
					next_position: number;
					race_id: string;
					race_name: string;
					student_id: string;
					stumbled_until: string | null;
					teacher_id: string;
					team_index: number;
					wrong_count: number;
				};
				ComputedFields: never;
				Insert: {
					correct_count?: number;
					joined_at?: string;
					next_position?: number;
					race_id: string;
					race_name: string;
					student_id: string;
					stumbled_until?: string | null;
					teacher_id: string;
					team_index: number;
					wrong_count?: number;
				};
				Update: {
					correct_count?: number;
					joined_at?: string;
					next_position?: number;
					race_id?: string;
					race_name?: string;
					student_id?: string;
					stumbled_until?: string | null;
					teacher_id?: string;
					team_index?: number;
					wrong_count?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'grand_prix_riders_race_id_teacher_id_fkey';
						columns: ['race_id', 'teacher_id'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_races';
						referencedColumns: ['id', 'teacher_id'];
					},
					{
						foreignKeyName: 'grand_prix_riders_race_id_team_index_fkey';
						columns: ['race_id', 'team_index'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_teams';
						referencedColumns: ['race_id', 'team_index'];
					},
					{
						foreignKeyName: 'grand_prix_riders_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'grand_prix_riders_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'grand_prix_riders_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			grand_prix_teams: {
				Row: {
					finish_line: number | null;
					race_id: string;
					strides: number;
					teacher_id: string;
					team_index: number;
				};
				ComputedFields: never;
				Insert: {
					finish_line?: number | null;
					race_id: string;
					strides?: number;
					teacher_id: string;
					team_index: number;
				};
				Update: {
					finish_line?: number | null;
					race_id?: string;
					strides?: number;
					teacher_id?: string;
					team_index?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'grand_prix_teams_race_id_teacher_id_fkey';
						columns: ['race_id', 'teacher_id'];
						isOneToOne: false;
						referencedRelation: 'grand_prix_races';
						referencedColumns: ['id', 'teacher_id'];
					}
				];
			};
			journal_entry_homework: {
				Row: {
					content: string;
					created_at: string;
					display_order: number;
					due_date: string | null;
					entry_id: string;
					id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					content: string;
					created_at?: string;
					display_order?: number;
					due_date?: string | null;
					entry_id: string;
					id?: string;
					updated_at?: string;
				};
				Update: {
					content?: string;
					created_at?: string;
					display_order?: number;
					due_date?: string | null;
					entry_id?: string;
					id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'journal_entry_homework_entry_id_fkey';
						columns: ['entry_id'];
						isOneToOne: false;
						referencedRelation: 'class_journal_entries';
						referencedColumns: ['id'];
					}
				];
			};
			journal_entry_points: {
				Row: {
					created_at: string;
					entry_id: string;
					id: string;
					point_id: string;
					source: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					entry_id: string;
					id?: string;
					point_id: string;
					source?: string;
				};
				Update: {
					created_at?: string;
					entry_id?: string;
					id?: string;
					point_id?: string;
					source?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'journal_entry_points_entry_id_fkey';
						columns: ['entry_id'];
						isOneToOne: false;
						referencedRelation: 'class_journal_entries';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'journal_entry_points_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					}
				];
			};
			journal_homework_completions: {
				Row: {
					completed_at: string;
					homework_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					completed_at?: string;
					homework_id: string;
					student_id: string;
				};
				Update: {
					completed_at?: string;
					homework_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'journal_homework_completions_homework_id_fkey';
						columns: ['homework_id'];
						isOneToOne: false;
						referencedRelation: 'journal_entry_homework';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'journal_homework_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'journal_homework_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'journal_homework_completions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			journal_homework_worksheets: {
				Row: {
					assignment_id: string | null;
					created_at: string;
					exercise_ids: string[] | null;
					homework_id: string;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id?: string | null;
					created_at?: string;
					exercise_ids?: string[] | null;
					homework_id: string;
					worksheet_id: string;
				};
				Update: {
					assignment_id?: string | null;
					created_at?: string;
					exercise_ids?: string[] | null;
					homework_id?: string;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'journal_homework_worksheets_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'journal_homework_worksheets_homework_id_fkey';
						columns: ['homework_id'];
						isOneToOne: false;
						referencedRelation: 'journal_entry_homework';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'journal_homework_worksheets_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			kanban_boards: {
				Row: {
					class_id: string | null;
					created_at: string;
					id: string;
					owner_id: string;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					created_at?: string;
					id?: string;
					owner_id: string;
					title: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string | null;
					created_at?: string;
					id?: string;
					owner_id?: string;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_boards_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_boards_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'kanban_boards_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_boards_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			kanban_card_assignees: {
				Row: {
					assigned_at: string;
					assigned_by: string | null;
					card_id: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by?: string | null;
					card_id: string;
					user_id: string;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string | null;
					card_id?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_card_assignees_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_card_id_fkey';
						columns: ['card_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_cards';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_card_assignees_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			kanban_card_tags: {
				Row: {
					card_id: string;
					created_at: string;
					tag_id: string;
				};
				ComputedFields: never;
				Insert: {
					card_id: string;
					created_at?: string;
					tag_id: string;
				};
				Update: {
					card_id?: string;
					created_at?: string;
					tag_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_card_tags_card_id_fkey';
						columns: ['card_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_cards';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'kanban_card_tags_tag_id_fkey';
						columns: ['tag_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_tags';
						referencedColumns: ['id'];
					}
				];
			};
			kanban_cards: {
				Row: {
					column_id: string;
					created_at: string;
					description: string | null;
					due_date: string | null;
					id: string;
					position: number;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					column_id: string;
					created_at?: string;
					description?: string | null;
					due_date?: string | null;
					id?: string;
					position: number;
					title: string;
					updated_at?: string;
				};
				Update: {
					column_id?: string;
					created_at?: string;
					description?: string | null;
					due_date?: string | null;
					id?: string;
					position?: number;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_cards_column_id_fkey';
						columns: ['column_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_columns';
						referencedColumns: ['id'];
					}
				];
			};
			kanban_columns: {
				Row: {
					board_id: string;
					created_at: string;
					id: string;
					position: number;
					title: string;
				};
				ComputedFields: never;
				Insert: {
					board_id: string;
					created_at?: string;
					id?: string;
					position: number;
					title: string;
				};
				Update: {
					board_id?: string;
					created_at?: string;
					id?: string;
					position?: number;
					title?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_columns_board_id_fkey';
						columns: ['board_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_boards';
						referencedColumns: ['id'];
					}
				];
			};
			kanban_tags: {
				Row: {
					board_id: string;
					color: Database['public']['Enums']['kanban_tag_color'];
					created_at: string;
					id: string;
					name: string;
				};
				ComputedFields: never;
				Insert: {
					board_id: string;
					color?: Database['public']['Enums']['kanban_tag_color'];
					created_at?: string;
					id?: string;
					name: string;
				};
				Update: {
					board_id?: string;
					color?: Database['public']['Enums']['kanban_tag_color'];
					created_at?: string;
					id?: string;
					name?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'kanban_tags_board_id_fkey';
						columns: ['board_id'];
						isOneToOne: false;
						referencedRelation: 'kanban_boards';
						referencedColumns: ['id'];
					}
				];
			};
			lesson_calendar_links: {
				Row: {
					created_at: string;
					last_read_at: string | null;
					teacher_id: string;
					token_hash: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					last_read_at?: string | null;
					teacher_id: string;
					token_hash: string;
				};
				Update: {
					created_at?: string;
					last_read_at?: string | null;
					teacher_id?: string;
					token_hash?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'lesson_calendar_links_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'lesson_calendar_links_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'lesson_calendar_links_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			marketplace_chat_messages: {
				Row: {
					created_at: string;
					flagged_reason: string | null;
					id: string;
					is_flagged: boolean | null;
					message: string;
					sender_id: string;
					trade_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					flagged_reason?: string | null;
					id?: string;
					is_flagged?: boolean | null;
					message: string;
					sender_id: string;
					trade_id: string;
				};
				Update: {
					created_at?: string;
					flagged_reason?: string | null;
					id?: string;
					is_flagged?: boolean | null;
					message?: string;
					sender_id?: string;
					trade_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_chat_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_chat_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_chat_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_chat_messages_trade_id_fkey';
						columns: ['trade_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_trades';
						referencedColumns: ['id'];
					}
				];
			};
			marketplace_config: {
				Row: {
					class_id: string | null;
					created_at: string;
					enabled_for_class: boolean | null;
					enabled_globally: boolean | null;
					id: string;
					listing_duration_days: number | null;
					max_listings_per_student: number | null;
					max_trades_per_day: number | null;
					school_id: string | null;
					updated_at: string;
					updated_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					created_at?: string;
					enabled_for_class?: boolean | null;
					enabled_globally?: boolean | null;
					id?: string;
					listing_duration_days?: number | null;
					max_listings_per_student?: number | null;
					max_trades_per_day?: number | null;
					school_id?: string | null;
					updated_at?: string;
					updated_by?: string | null;
				};
				Update: {
					class_id?: string | null;
					created_at?: string;
					enabled_for_class?: boolean | null;
					enabled_globally?: boolean | null;
					id?: string;
					listing_duration_days?: number | null;
					max_listings_per_student?: number | null;
					max_trades_per_day?: number | null;
					school_id?: string | null;
					updated_at?: string;
					updated_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_config_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: true;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_config_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: true;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					}
				];
			};
			marketplace_listing_views: {
				Row: {
					id: string;
					listing_id: string;
					user_id: string;
					viewed_at: string;
				};
				ComputedFields: never;
				Insert: {
					id?: string;
					listing_id: string;
					user_id: string;
					viewed_at?: string;
				};
				Update: {
					id?: string;
					listing_id?: string;
					user_id?: string;
					viewed_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_listing_views_listing_id_fkey';
						columns: ['listing_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_listings';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_listing_views_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_listing_views_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_listing_views_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			marketplace_listings: {
				Row: {
					cancelled_at: string | null;
					completed_at: string | null;
					created_at: string;
					creator_id: string;
					expires_at: string;
					id: string;
					listing_type: string;
					max_proposals: number | null;
					offered_card_ids: string[] | null;
					offered_gidouilles: number | null;
					proposal_count: number | null;
					school_id: string;
					status: string;
					view_count: number | null;
					wanted_card_template_ids: string[] | null;
					wanted_gidouilles: number | null;
				};
				ComputedFields: never;
				Insert: {
					cancelled_at?: string | null;
					completed_at?: string | null;
					created_at?: string;
					creator_id: string;
					expires_at: string;
					id?: string;
					listing_type: string;
					max_proposals?: number | null;
					offered_card_ids?: string[] | null;
					offered_gidouilles?: number | null;
					proposal_count?: number | null;
					school_id: string;
					status?: string;
					view_count?: number | null;
					wanted_card_template_ids?: string[] | null;
					wanted_gidouilles?: number | null;
				};
				Update: {
					cancelled_at?: string | null;
					completed_at?: string | null;
					created_at?: string;
					creator_id?: string;
					expires_at?: string;
					id?: string;
					listing_type?: string;
					max_proposals?: number | null;
					offered_card_ids?: string[] | null;
					offered_gidouilles?: number | null;
					proposal_count?: number | null;
					school_id?: string;
					status?: string;
					view_count?: number | null;
					wanted_card_template_ids?: string[] | null;
					wanted_gidouilles?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_listings_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_listings_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_listings_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_listings_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					}
				];
			};
			marketplace_locked_cards: {
				Row: {
					card_instance_id: string;
					id: string;
					locked_at: string;
					locked_entity_id: string;
					locked_for: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					card_instance_id: string;
					id?: string;
					locked_at?: string;
					locked_entity_id: string;
					locked_for: string;
					student_id: string;
				};
				Update: {
					card_instance_id?: string;
					id?: string;
					locked_at?: string;
					locked_entity_id?: string;
					locked_for?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_locked_cards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_locked_cards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_locked_cards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			marketplace_proposals: {
				Row: {
					created_at: string;
					id: string;
					listing_id: string;
					message: string | null;
					offered_card_ids: string[] | null;
					offered_gidouilles: number | null;
					proposer_id: string;
					responded_at: string | null;
					response_message: string | null;
					status: string;
					withdrawn_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					listing_id: string;
					message?: string | null;
					offered_card_ids?: string[] | null;
					offered_gidouilles?: number | null;
					proposer_id: string;
					responded_at?: string | null;
					response_message?: string | null;
					status?: string;
					withdrawn_at?: string | null;
				};
				Update: {
					created_at?: string;
					id?: string;
					listing_id?: string;
					message?: string | null;
					offered_card_ids?: string[] | null;
					offered_gidouilles?: number | null;
					proposer_id?: string;
					responded_at?: string | null;
					response_message?: string | null;
					status?: string;
					withdrawn_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_proposals_listing_id_fkey';
						columns: ['listing_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_listings';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_proposals_proposer_id_fkey';
						columns: ['proposer_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_proposals_proposer_id_fkey';
						columns: ['proposer_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_proposals_proposer_id_fkey';
						columns: ['proposer_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			marketplace_trade_offers: {
				Row: {
					created_at: string;
					id: string;
					initiator_cards: string[] | null;
					initiator_gidouilles: number | null;
					message: string | null;
					offer_number: number;
					offered_by: string;
					partner_cards: string[] | null;
					partner_gidouilles: number | null;
					responded_at: string | null;
					status: string;
					trade_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					initiator_cards?: string[] | null;
					initiator_gidouilles?: number | null;
					message?: string | null;
					offer_number: number;
					offered_by: string;
					partner_cards?: string[] | null;
					partner_gidouilles?: number | null;
					responded_at?: string | null;
					status?: string;
					trade_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					initiator_cards?: string[] | null;
					initiator_gidouilles?: number | null;
					message?: string | null;
					offer_number?: number;
					offered_by?: string;
					partner_cards?: string[] | null;
					partner_gidouilles?: number | null;
					responded_at?: string | null;
					status?: string;
					trade_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_trade_offers_offered_by_fkey';
						columns: ['offered_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trade_offers_offered_by_fkey';
						columns: ['offered_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_trade_offers_offered_by_fkey';
						columns: ['offered_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trade_offers_trade_id_fkey';
						columns: ['trade_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_trades';
						referencedColumns: ['id'];
					}
				];
			};
			marketplace_trades: {
				Row: {
					cancelled_at: string | null;
					completed_at: string | null;
					confirmation_started_at: string | null;
					confirmed_by_initiator: boolean | null;
					confirmed_by_partner: boolean | null;
					conversation_id: string | null;
					created_at: string;
					current_offer: Json | null;
					final_trade: Json | null;
					id: string;
					initiator_id: string;
					last_offer_by: string | null;
					listing_id: string | null;
					partner_id: string;
					proposal_id: string | null;
					status: string;
					trade_type: string;
					updated_at: string;
					validated_at: string | null;
					validated_by_initiator: boolean;
					validated_by_partner: boolean;
				};
				ComputedFields: never;
				Insert: {
					cancelled_at?: string | null;
					completed_at?: string | null;
					confirmation_started_at?: string | null;
					confirmed_by_initiator?: boolean | null;
					confirmed_by_partner?: boolean | null;
					conversation_id?: string | null;
					created_at?: string;
					current_offer?: Json | null;
					final_trade?: Json | null;
					id?: string;
					initiator_id: string;
					last_offer_by?: string | null;
					listing_id?: string | null;
					partner_id: string;
					proposal_id?: string | null;
					status?: string;
					trade_type: string;
					updated_at?: string;
					validated_at?: string | null;
					validated_by_initiator?: boolean;
					validated_by_partner?: boolean;
				};
				Update: {
					cancelled_at?: string | null;
					completed_at?: string | null;
					confirmation_started_at?: string | null;
					confirmed_by_initiator?: boolean | null;
					confirmed_by_partner?: boolean | null;
					conversation_id?: string | null;
					created_at?: string;
					current_offer?: Json | null;
					final_trade?: Json | null;
					id?: string;
					initiator_id?: string;
					last_offer_by?: string | null;
					listing_id?: string | null;
					partner_id?: string;
					proposal_id?: string | null;
					status?: string;
					trade_type?: string;
					updated_at?: string;
					validated_at?: string | null;
					validated_by_initiator?: boolean;
					validated_by_partner?: boolean;
				};
				Relationships: [
					{
						foreignKeyName: 'marketplace_trades_initiator_id_fkey';
						columns: ['initiator_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_initiator_id_fkey';
						columns: ['initiator_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_trades_initiator_id_fkey';
						columns: ['initiator_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_last_offer_by_fkey';
						columns: ['last_offer_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_last_offer_by_fkey';
						columns: ['last_offer_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_trades_last_offer_by_fkey';
						columns: ['last_offer_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_listing_id_fkey';
						columns: ['listing_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_listings';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_trades_partner_id_fkey';
						columns: ['partner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_partner_id_fkey';
						columns: ['partner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'marketplace_trades_partner_id_fkey';
						columns: ['partner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'marketplace_trades_proposal_id_fkey';
						columns: ['proposal_id'];
						isOneToOne: false;
						referencedRelation: 'marketplace_proposals';
						referencedColumns: ['id'];
					}
				];
			};
			math_competence_subdimensions: {
				Row: {
					created_at: string;
					description: string | null;
					display_order: number;
					id: string;
					letter: string;
					math_competence_id: string;
					name: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					description?: string | null;
					display_order: number;
					id?: string;
					letter: string;
					math_competence_id: string;
					name: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					description?: string | null;
					display_order?: number;
					id?: string;
					letter?: string;
					math_competence_id?: string;
					name?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'math_competence_subdimensions_math_competence_id_fkey';
						columns: ['math_competence_id'];
						isOneToOne: false;
						referencedRelation: 'math_competences';
						referencedColumns: ['id'];
					}
				];
			};
			math_competences: {
				Row: {
					code: string;
					created_at: string;
					description: string | null;
					display_order: number;
					gloss_for_student: string;
					id: string;
					name: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					code: string;
					created_at?: string;
					description?: string | null;
					display_order: number;
					gloss_for_student: string;
					id?: string;
					name: string;
					updated_at?: string;
				};
				Update: {
					code?: string;
					created_at?: string;
					description?: string | null;
					display_order?: number;
					gloss_for_student?: string;
					id?: string;
					name?: string;
					updated_at?: string;
				};
				Relationships: [];
			};
			mathemo_scores: {
				Row: {
					best_word_length: number;
					created_at: string;
					first_try_count: number;
					games_played: number;
					games_won: number;
					id: string;
					total_score: number;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					best_word_length?: number;
					created_at?: string;
					first_try_count?: number;
					games_played?: number;
					games_won?: number;
					id?: string;
					total_score?: number;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					best_word_length?: number;
					created_at?: string;
					first_try_count?: number;
					games_played?: number;
					games_won?: number;
					id?: string;
					total_score?: number;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [];
			};
			message_attachments: {
				Row: {
					created_at: string | null;
					file_name: string;
					file_size: number;
					file_type: string;
					id: string;
					message_id: string;
					public_url: string;
					storage_path: string;
					uploaded_by: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					file_name: string;
					file_size: number;
					file_type: string;
					id?: string;
					message_id: string;
					public_url: string;
					storage_path: string;
					uploaded_by: string;
				};
				Update: {
					created_at?: string | null;
					file_name?: string;
					file_size?: number;
					file_type?: string;
					id?: string;
					message_id?: string;
					public_url?: string;
					storage_path?: string;
					uploaded_by?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'message_attachments_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_attachments_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_attachments_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_attachments_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_attachments_v2: {
				Row: {
					file_name: string;
					file_size: number;
					file_type: string;
					id: string;
					message_id: string;
					public_url: string | null;
					storage_path: string;
					uploaded_at: string;
					uploaded_by: string;
				};
				ComputedFields: never;
				Insert: {
					file_name: string;
					file_size: number;
					file_type: string;
					id?: string;
					message_id: string;
					public_url?: string | null;
					storage_path: string;
					uploaded_at?: string;
					uploaded_by: string;
				};
				Update: {
					file_name?: string;
					file_size?: number;
					file_type?: string;
					id?: string;
					message_id?: string;
					public_url?: string | null;
					storage_path?: string;
					uploaded_at?: string;
					uploaded_by?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'message_attachments_v2_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_attachments_v2_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_attachments_v2_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_attachments_v2_uploaded_by_fkey';
						columns: ['uploaded_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_drafts: {
				Row: {
					author_id: string;
					class_id: string | null;
					content: Json | null;
					created_at: string;
					id: string;
					is_group_message: boolean | null;
					last_autosave_at: string | null;
					recipient_ids: string[] | null;
					replying_to_message_id: string | null;
					subject: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					author_id: string;
					class_id?: string | null;
					content?: Json | null;
					created_at?: string;
					id?: string;
					is_group_message?: boolean | null;
					last_autosave_at?: string | null;
					recipient_ids?: string[] | null;
					replying_to_message_id?: string | null;
					subject?: string | null;
					updated_at?: string;
				};
				Update: {
					author_id?: string;
					class_id?: string | null;
					content?: Json | null;
					created_at?: string;
					id?: string;
					is_group_message?: boolean | null;
					last_autosave_at?: string | null;
					recipient_ids?: string[] | null;
					replying_to_message_id?: string | null;
					subject?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'message_drafts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_drafts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_drafts_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_drafts_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_drafts_replying_to_message_id_fkey';
						columns: ['replying_to_message_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					}
				];
			};
			message_inbox: {
				Row: {
					deleted: boolean | null;
					folder_id: string | null;
					id: string;
					is_starred: boolean | null;
					message_id: string;
					read_at: string | null;
					received_at: string;
					recipient_id: string;
					status: string;
				};
				ComputedFields: never;
				Insert: {
					deleted?: boolean | null;
					folder_id?: string | null;
					id?: string;
					is_starred?: boolean | null;
					message_id: string;
					read_at?: string | null;
					received_at?: string;
					recipient_id: string;
					status?: string;
				};
				Update: {
					deleted?: boolean | null;
					folder_id?: string | null;
					id?: string;
					is_starred?: boolean | null;
					message_id?: string;
					read_at?: string | null;
					received_at?: string;
					recipient_id?: string;
					status?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'fk_message_inbox_folder';
						columns: ['folder_id'];
						isOneToOne: false;
						referencedRelation: 'user_folders';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_inbox_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_inbox_recipient_id_fkey';
						columns: ['recipient_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_inbox_recipient_id_fkey';
						columns: ['recipient_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_inbox_recipient_id_fkey';
						columns: ['recipient_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_moderation_logs: {
				Row: {
					action: string;
					class_id: string | null;
					created_at: string;
					id: string;
					message_id: string | null;
					moderator_id: string;
					reason: string | null;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					action: string;
					class_id?: string | null;
					created_at?: string;
					id?: string;
					message_id?: string | null;
					moderator_id: string;
					reason?: string | null;
					student_id?: string | null;
				};
				Update: {
					action?: string;
					class_id?: string | null;
					created_at?: string;
					id?: string;
					message_id?: string | null;
					moderator_id?: string;
					reason?: string | null;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'message_moderation_logs_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_moderation_logs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_reactions: {
				Row: {
					created_at: string | null;
					emoji: string;
					id: string;
					message_id: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					emoji: string;
					id?: string;
					message_id: string;
					user_id: string;
				};
				Update: {
					created_at?: string | null;
					emoji?: string;
					id?: string;
					message_id?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'message_reactions_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_reactions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_reactions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_reactions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_reports: {
				Row: {
					created_at: string | null;
					details: string | null;
					id: string;
					message_id: string;
					reason: string;
					reported_by: string;
					review_notes: string | null;
					reviewed_at: string | null;
					reviewed_by: string | null;
					status: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					details?: string | null;
					id?: string;
					message_id: string;
					reason: string;
					reported_by: string;
					review_notes?: string | null;
					reviewed_at?: string | null;
					reviewed_by?: string | null;
					status?: string | null;
				};
				Update: {
					created_at?: string | null;
					details?: string | null;
					id?: string;
					message_id?: string;
					reason?: string;
					reported_by?: string;
					review_notes?: string | null;
					reviewed_at?: string | null;
					reviewed_by?: string | null;
					status?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'message_reports_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: false;
						referencedRelation: 'messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_reports_reported_by_fkey';
						columns: ['reported_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_reports_reported_by_fkey';
						columns: ['reported_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_reports_reported_by_fkey';
						columns: ['reported_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'message_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'message_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			message_search_index: {
				Row: {
					content_tsv: unknown;
					has_attachments: boolean | null;
					message_id: string;
					recipient_count: number | null;
					search_tsv: unknown;
					sender_name: string;
					sender_role: string;
					sent_at: string;
					subject_tsv: unknown;
				};
				ComputedFields: never;
				Insert: {
					content_tsv?: unknown;
					has_attachments?: boolean | null;
					message_id: string;
					recipient_count?: number | null;
					search_tsv?: never;
					sender_name: string;
					sender_role: string;
					sent_at: string;
					subject_tsv?: unknown;
				};
				Update: {
					content_tsv?: unknown;
					has_attachments?: boolean | null;
					message_id?: string;
					recipient_count?: number | null;
					search_tsv?: never;
					sender_name?: string;
					sender_role?: string;
					sent_at?: string;
					subject_tsv?: unknown;
				};
				Relationships: [
					{
						foreignKeyName: 'message_search_index_message_id_fkey';
						columns: ['message_id'];
						isOneToOne: true;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					}
				];
			};
			messages: {
				Row: {
					content: NonNullable<Json>;
					conversation_id: string;
					created_at: string | null;
					deleted_at: string | null;
					edited_at: string | null;
					flag_reason: string | null;
					id: string;
					is_flagged: boolean | null;
					is_reported: boolean | null;
					plain_text: string | null;
					sender_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					content: NonNullable<Json>;
					conversation_id: string;
					created_at?: string | null;
					deleted_at?: string | null;
					edited_at?: string | null;
					flag_reason?: string | null;
					id?: string;
					is_flagged?: boolean | null;
					is_reported?: boolean | null;
					plain_text?: string | null;
					sender_id?: string | null;
				};
				Update: {
					content?: NonNullable<Json>;
					conversation_id?: string;
					created_at?: string | null;
					deleted_at?: string | null;
					edited_at?: string | null;
					flag_reason?: string | null;
					id?: string;
					is_flagged?: boolean | null;
					is_reported?: boolean | null;
					plain_text?: string | null;
					sender_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'messages_conversation_id_fkey';
						columns: ['conversation_id'];
						isOneToOne: false;
						referencedRelation: 'conversations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'messages_conversation_id_fkey';
						columns: ['conversation_id'];
						isOneToOne: false;
						referencedRelation: 'user_conversations_view';
						referencedColumns: ['conversation_id'];
					},
					{
						foreignKeyName: 'messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			migration_images: {
				Row: {
					created_at: string | null;
					error_message: string | null;
					file_size: number | null;
					id: string;
					migrated_at: string | null;
					migration_status: string;
					new_path: string;
					old_path: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					error_message?: string | null;
					file_size?: number | null;
					id?: string;
					migrated_at?: string | null;
					migration_status: string;
					new_path: string;
					old_path: string;
				};
				Update: {
					created_at?: string | null;
					error_message?: string | null;
					file_size?: number | null;
					id?: string;
					migrated_at?: string | null;
					migration_status?: string;
					new_path?: string;
					old_path?: string;
				};
				Relationships: [];
			};
			minesweeper_achievements: {
				Row: {
					created_at: string;
					description: string;
					difficulty_specific: boolean;
					icon: string;
					id: string;
					name: string;
					unlock_condition: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					description: string;
					difficulty_specific?: boolean;
					icon: string;
					id: string;
					name: string;
					unlock_condition: string;
				};
				Update: {
					created_at?: string;
					description?: string;
					difficulty_specific?: boolean;
					icon?: string;
					id?: string;
					name?: string;
					unlock_condition?: string;
				};
				Relationships: [];
			};
			minesweeper_games: {
				Row: {
					cells_revealed: number | null;
					completed_at: string | null;
					created_at: string;
					difficulty: string;
					flags_used: number | null;
					gidouilles_awarded: number | null;
					grid_state: NonNullable<Json>;
					hint_penalty_applied: boolean;
					hints_used: number;
					id: string;
					mines_count: number;
					points_earned: number;
					reduced_penalty_hints: number;
					started_at: string | null;
					status: string;
					student_id: string | null;
					time_seconds: number | null;
					undo_used: boolean;
				};
				ComputedFields: never;
				Insert: {
					cells_revealed?: number | null;
					completed_at?: string | null;
					created_at?: string;
					difficulty: string;
					flags_used?: number | null;
					gidouilles_awarded?: number | null;
					grid_state: NonNullable<Json>;
					hint_penalty_applied?: boolean;
					hints_used?: number;
					id?: string;
					mines_count: number;
					points_earned?: number;
					reduced_penalty_hints?: number;
					started_at?: string | null;
					status: string;
					student_id?: string | null;
					time_seconds?: number | null;
					undo_used?: boolean;
				};
				Update: {
					cells_revealed?: number | null;
					completed_at?: string | null;
					created_at?: string;
					difficulty?: string;
					flags_used?: number | null;
					gidouilles_awarded?: number | null;
					grid_state?: NonNullable<Json>;
					hint_penalty_applied?: boolean;
					hints_used?: number;
					id?: string;
					mines_count?: number;
					points_earned?: number;
					reduced_penalty_hints?: number;
					started_at?: string | null;
					status?: string;
					student_id?: string | null;
					time_seconds?: number | null;
					undo_used?: boolean;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			minesweeper_multiplayer_game_state: {
				Row: {
					cells_revealed: number | null;
					flags_used: number | null;
					last_action: Json | null;
					match_id: string;
					player_id: string;
					time_elapsed: number | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					cells_revealed?: number | null;
					flags_used?: number | null;
					last_action?: Json | null;
					match_id: string;
					player_id: string;
					time_elapsed?: number | null;
					updated_at?: string;
				};
				Update: {
					cells_revealed?: number | null;
					flags_used?: number | null;
					last_action?: Json | null;
					match_id?: string;
					player_id?: string;
					time_elapsed?: number | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_multiplayer_game_state_match_id_fkey';
						columns: ['match_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_multiplayer_matches';
						referencedColumns: ['id'];
					}
				];
			};
			minesweeper_multiplayer_matches: {
				Row: {
					completed_at: string | null;
					created_at: string;
					difficulty: string;
					duration_seconds: number | null;
					elo_change: number | null;
					id: string;
					loser_reward: number | null;
					match_type: string;
					player1_gidouilles: number | null;
					player1_id: string;
					player1_time: number | null;
					player2_gidouilles: number | null;
					player2_id: string;
					player2_time: number | null;
					seed: string;
					started_at: string | null;
					status: string;
					winner_id: string | null;
					winner_reward: number | null;
				};
				ComputedFields: never;
				Insert: {
					completed_at?: string | null;
					created_at?: string;
					difficulty: string;
					duration_seconds?: number | null;
					elo_change?: number | null;
					id?: string;
					loser_reward?: number | null;
					match_type: string;
					player1_gidouilles?: number | null;
					player1_id: string;
					player1_time?: number | null;
					player2_gidouilles?: number | null;
					player2_id: string;
					player2_time?: number | null;
					seed: string;
					started_at?: string | null;
					status?: string;
					winner_id?: string | null;
					winner_reward?: number | null;
				};
				Update: {
					completed_at?: string | null;
					created_at?: string;
					difficulty?: string;
					duration_seconds?: number | null;
					elo_change?: number | null;
					id?: string;
					loser_reward?: number | null;
					match_type?: string;
					player1_gidouilles?: number | null;
					player1_id?: string;
					player1_time?: number | null;
					player2_gidouilles?: number | null;
					player2_id?: string;
					player2_time?: number | null;
					seed?: string;
					started_at?: string | null;
					status?: string;
					winner_id?: string | null;
					winner_reward?: number | null;
				};
				Relationships: [];
			};
			minesweeper_multiplayer_queue: {
				Row: {
					difficulty: string;
					id: string;
					joined_at: string;
					match_type: string;
					rank: number | null;
					status: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					difficulty: string;
					id?: string;
					joined_at?: string;
					match_type?: string;
					rank?: number | null;
					status?: string;
					student_id: string;
				};
				Update: {
					difficulty?: string;
					id?: string;
					joined_at?: string;
					match_type?: string;
					rank?: number | null;
					status?: string;
					student_id?: string;
				};
				Relationships: [];
			};
			minesweeper_player_stats: {
				Row: {
					best_win_streak: number | null;
					created_at: string;
					games_played: number | null;
					games_won: number | null;
					quick_losses: number | null;
					quick_wins: number | null;
					rank: number | null;
					ranked_best_streak: number | null;
					ranked_losses: number | null;
					ranked_win_streak: number | null;
					ranked_wins: number | null;
					season: string;
					student_id: string;
					total_gidouilles_earned: number | null;
					total_matches: number | null;
					updated_at: string;
					win_streak: number | null;
				};
				ComputedFields: never;
				Insert: {
					best_win_streak?: number | null;
					created_at?: string;
					games_played?: number | null;
					games_won?: number | null;
					quick_losses?: number | null;
					quick_wins?: number | null;
					rank?: number | null;
					ranked_best_streak?: number | null;
					ranked_losses?: number | null;
					ranked_win_streak?: number | null;
					ranked_wins?: number | null;
					season?: string;
					student_id: string;
					total_gidouilles_earned?: number | null;
					total_matches?: number | null;
					updated_at?: string;
					win_streak?: number | null;
				};
				Update: {
					best_win_streak?: number | null;
					created_at?: string;
					games_played?: number | null;
					games_won?: number | null;
					quick_losses?: number | null;
					quick_wins?: number | null;
					rank?: number | null;
					ranked_best_streak?: number | null;
					ranked_losses?: number | null;
					ranked_win_streak?: number | null;
					ranked_wins?: number | null;
					season?: string;
					student_id?: string;
					total_gidouilles_earned?: number | null;
					total_matches?: number | null;
					updated_at?: string;
					win_streak?: number | null;
				};
				Relationships: [];
			};
			minesweeper_reference_times: {
				Row: {
					calculated_at: string | null;
					created_at: string;
					cycle: string;
					difficulty: string;
					fallback_time: number;
					max_bound: number;
					min_bound: number;
					min_samples: number;
					reference_time: number;
					sample_count: number | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					calculated_at?: string | null;
					created_at?: string;
					cycle: string;
					difficulty: string;
					fallback_time: number;
					max_bound: number;
					min_bound: number;
					min_samples?: number;
					reference_time: number;
					sample_count?: number | null;
					updated_at?: string;
				};
				Update: {
					calculated_at?: string | null;
					created_at?: string;
					cycle?: string;
					difficulty?: string;
					fallback_time?: number;
					max_bound?: number;
					min_bound?: number;
					min_samples?: number;
					reference_time?: number;
					sample_count?: number | null;
					updated_at?: string;
				};
				Relationships: [];
			};
			minesweeper_reference_times_history: {
				Row: {
					created_at: string;
					cycle: string;
					difficulty: string;
					id: string;
					reference_time: number;
					sample_count: number;
					week_end: string;
					week_start: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					cycle: string;
					difficulty: string;
					id?: string;
					reference_time: number;
					sample_count: number;
					week_end: string;
					week_start: string;
				};
				Update: {
					created_at?: string;
					cycle?: string;
					difficulty?: string;
					id?: string;
					reference_time?: number;
					sample_count?: number;
					week_end?: string;
					week_start?: string;
				};
				Relationships: [];
			};
			minesweeper_student_achievements: {
				Row: {
					achievement_id: string;
					difficulty: string | null;
					game_id: string | null;
					id: string;
					student_id: string;
					unlocked_at: string;
				};
				ComputedFields: never;
				Insert: {
					achievement_id: string;
					difficulty?: string | null;
					game_id?: string | null;
					id?: string;
					student_id: string;
					unlocked_at?: string;
				};
				Update: {
					achievement_id?: string;
					difficulty?: string | null;
					game_id?: string | null;
					id?: string;
					student_id?: string;
					unlocked_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_student_achievements_achievement_id_fkey';
						columns: ['achievement_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_achievements';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_student_achievements_achievement_id_fkey';
						columns: ['achievement_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['achievement_id'];
					},
					{
						foreignKeyName: 'minesweeper_student_achievements_game_id_fkey';
						columns: ['game_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_games';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			minesweeper_tournament_3bv_reference: {
				Row: {
					cycle: string;
					difficulty: string;
					reference_3bvs: number;
					sample_count: number;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					cycle: string;
					difficulty: string;
					reference_3bvs: number;
					sample_count?: number;
					updated_at?: string;
				};
				Update: {
					cycle?: string;
					difficulty?: string;
					reference_3bvs?: number;
					sample_count?: number;
					updated_at?: string;
				};
				Relationships: [];
			};
			minesweeper_tournament_classes: {
				Row: {
					class_id: string;
					tournament_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					tournament_id: string;
				};
				Update: {
					class_id?: string;
					tournament_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_tournament_classes_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_classes_tournament_id_fkey';
						columns: ['tournament_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_tournaments';
						referencedColumns: ['id'];
					}
				];
			};
			minesweeper_tournament_games: {
				Row: {
					completed_at: string | null;
					game_number: number;
					grid_3bv: number | null;
					grid_state: Json | null;
					id: string;
					score: number | null;
					seed: string;
					started_at: string;
					status: string;
					student_id: string;
					time_seconds: number | null;
					tournament_id: string;
				};
				ComputedFields: never;
				Insert: {
					completed_at?: string | null;
					game_number: number;
					grid_3bv?: number | null;
					grid_state?: Json | null;
					id?: string;
					score?: number | null;
					seed: string;
					started_at?: string;
					status?: string;
					student_id: string;
					time_seconds?: number | null;
					tournament_id: string;
				};
				Update: {
					completed_at?: string | null;
					game_number?: number;
					grid_3bv?: number | null;
					grid_state?: Json | null;
					id?: string;
					score?: number | null;
					seed?: string;
					started_at?: string;
					status?: string;
					student_id?: string;
					time_seconds?: number | null;
					tournament_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_tournament_id_fkey';
						columns: ['tournament_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_tournaments';
						referencedColumns: ['id'];
					}
				];
			};
			minesweeper_tournaments: {
				Row: {
					created_at: string;
					creator_id: string;
					creator_role: string;
					description: string | null;
					difficulty: string;
					end_date: string;
					id: string;
					name: string;
					podium_places: number;
					podium_rewards: NonNullable<Json>;
					scope: string;
					start_date: string;
					status: string;
					top_x_games: number;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					creator_id: string;
					creator_role: string;
					description?: string | null;
					difficulty: string;
					end_date: string;
					id?: string;
					name: string;
					podium_places?: number;
					podium_rewards?: NonNullable<Json>;
					scope: string;
					start_date: string;
					status?: string;
					top_x_games?: number;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					creator_id?: string;
					creator_role?: string;
					description?: string | null;
					difficulty?: string;
					end_date?: string;
					id?: string;
					name?: string;
					podium_places?: number;
					podium_rewards?: NonNullable<Json>;
					scope?: string;
					start_date?: string;
					status?: string;
					top_x_games?: number;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'minesweeper_tournaments_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_tournaments_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_tournaments_creator_id_fkey';
						columns: ['creator_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			moderation_logs: {
				Row: {
					action: string;
					created_at: string;
					id: string;
					metadata: Json | null;
					moderator_id: string | null;
					reason: string | null;
					target_id: string;
					target_type: string;
				};
				ComputedFields: never;
				Insert: {
					action: string;
					created_at?: string;
					id?: string;
					metadata?: Json | null;
					moderator_id?: string | null;
					reason?: string | null;
					target_id: string;
					target_type: string;
				};
				Update: {
					action?: string;
					created_at?: string;
					id?: string;
					metadata?: Json | null;
					moderator_id?: string | null;
					reason?: string | null;
					target_id?: string;
					target_type?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'moderation_logs_moderator_id_fkey';
						columns: ['moderator_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			notification_reads: {
				Row: {
					created_at: string;
					id: string;
					notification_id: string;
					read_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					notification_id: string;
					read_at?: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					notification_id?: string;
					read_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'notification_reads_notification_id_fkey';
						columns: ['notification_id'];
						isOneToOne: false;
						referencedRelation: 'notifications';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'notification_reads_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'notification_reads_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'notification_reads_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			notifications: {
				Row: {
					about_user_id: string | null;
					action_label: string | null;
					action_url: string | null;
					created_at: string;
					created_by: string | null;
					deleted_at: string | null;
					expires_at: string;
					id: string;
					is_system: boolean;
					message: string;
					metadata: Json | null;
					priority: string;
					system_event_type: string | null;
					target_class_ids: string[] | null;
					target_roles: string[] | null;
					target_type: string;
					target_user_ids: string[] | null;
					title: string;
					type: string;
				};
				ComputedFields: never;
				Insert: {
					about_user_id?: string | null;
					action_label?: string | null;
					action_url?: string | null;
					created_at?: string;
					created_by?: string | null;
					deleted_at?: string | null;
					expires_at?: string;
					id?: string;
					is_system?: boolean;
					message: string;
					metadata?: Json | null;
					priority?: string;
					system_event_type?: string | null;
					target_class_ids?: string[] | null;
					target_roles?: string[] | null;
					target_type: string;
					target_user_ids?: string[] | null;
					title: string;
					type: string;
				};
				Update: {
					about_user_id?: string | null;
					action_label?: string | null;
					action_url?: string | null;
					created_at?: string;
					created_by?: string | null;
					deleted_at?: string | null;
					expires_at?: string;
					id?: string;
					is_system?: boolean;
					message?: string;
					metadata?: Json | null;
					priority?: string;
					system_event_type?: string | null;
					target_class_ids?: string[] | null;
					target_roles?: string[] | null;
					target_type?: string;
					target_user_ids?: string[] | null;
					title?: string;
					type?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'notifications_about_user_id_fkey';
						columns: ['about_user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'notifications_about_user_id_fkey';
						columns: ['about_user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'notifications_about_user_id_fkey';
						columns: ['about_user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'notifications_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'notifications_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'notifications_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			observables: {
				Row: {
					created_at: string;
					display_order: number;
					id: string;
					name: string;
					observable_code: string;
					subdimension_id: string;
					teacher_grid_text: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					display_order: number;
					id?: string;
					name: string;
					observable_code: string;
					subdimension_id: string;
					teacher_grid_text?: string | null;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					display_order?: number;
					id?: string;
					name?: string;
					observable_code?: string;
					subdimension_id?: string;
					teacher_grid_text?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'observables_subdimension_id_fkey';
						columns: ['subdimension_id'];
						isOneToOne: false;
						referencedRelation: 'math_competence_subdimensions';
						referencedColumns: ['id'];
					}
				];
			};
			orphaned_documents: {
				Row: {
					file_name: string;
					file_size: number | null;
					id: string;
					mime_type: string | null;
					original_chapter_id: string;
					original_class_id: string;
					original_created_at: string | null;
					original_document_id: string;
					orphaned_at: string;
					orphaned_storage_path: string;
					teacher_id: string;
					title: string;
				};
				ComputedFields: never;
				Insert: {
					file_name: string;
					file_size?: number | null;
					id?: string;
					mime_type?: string | null;
					original_chapter_id: string;
					original_class_id: string;
					original_created_at?: string | null;
					original_document_id: string;
					orphaned_at?: string;
					orphaned_storage_path: string;
					teacher_id: string;
					title: string;
				};
				Update: {
					file_name?: string;
					file_size?: number | null;
					id?: string;
					mime_type?: string | null;
					original_chapter_id?: string;
					original_class_id?: string;
					original_created_at?: string | null;
					original_document_id?: string;
					orphaned_at?: string;
					orphaned_storage_path?: string;
					teacher_id?: string;
					title?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'orphaned_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'orphaned_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'orphaned_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			parent_carnet_links: {
				Row: {
					access_count: number;
					contact_id: string;
					created_at: string;
					expires_at: string;
					id: string;
					last_accessed_at: string | null;
					revoked_at: string | null;
					token_hash: string;
				};
				ComputedFields: never;
				Insert: {
					access_count?: number;
					contact_id: string;
					created_at?: string;
					expires_at: string;
					id?: string;
					last_accessed_at?: string | null;
					revoked_at?: string | null;
					token_hash: string;
				};
				Update: {
					access_count?: number;
					contact_id?: string;
					created_at?: string;
					expires_at?: string;
					id?: string;
					last_accessed_at?: string | null;
					revoked_at?: string | null;
					token_hash?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parent_carnet_links_contact_id_fkey';
						columns: ['contact_id'];
						isOneToOne: false;
						referencedRelation: 'parent_contacts';
						referencedColumns: ['id'];
					}
				];
			};
			parent_contacts: {
				Row: {
					confirm_expires_at: string | null;
					confirm_last_sent_at: string | null;
					confirm_sent_count: number;
					confirm_token_hash: string | null;
					confirmed_at: string | null;
					consent_id: string | null;
					created_at: string;
					created_by: string | null;
					email: string | null;
					email_hash: string;
					emails_stopped_at: string | null;
					id: string;
					orphaned_since: string | null;
					source: string;
					status: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					confirm_expires_at?: string | null;
					confirm_last_sent_at?: string | null;
					confirm_sent_count?: number;
					confirm_token_hash?: string | null;
					confirmed_at?: string | null;
					consent_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					email?: string | null;
					email_hash: string;
					emails_stopped_at?: string | null;
					id?: string;
					orphaned_since?: string | null;
					source: string;
					status?: string;
					student_id: string;
				};
				Update: {
					confirm_expires_at?: string | null;
					confirm_last_sent_at?: string | null;
					confirm_sent_count?: number;
					confirm_token_hash?: string | null;
					confirmed_at?: string | null;
					consent_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					email?: string | null;
					email_hash?: string;
					emails_stopped_at?: string | null;
					id?: string;
					orphaned_since?: string | null;
					source?: string;
					status?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parent_contacts_consent_id_fkey';
						columns: ['consent_id'];
						isOneToOne: false;
						referencedRelation: 'parental_consents';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_contacts_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parent_contacts_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_contacts_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parent_contacts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parent_contacts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_contacts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			parent_exception_episodes: {
				Row: {
					closed_at: string | null;
					contact_id: string;
					evaluation_id: string | null;
					id: string;
					notified_at: string | null;
					opened_at: string;
					reason: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					closed_at?: string | null;
					contact_id: string;
					evaluation_id?: string | null;
					id?: string;
					notified_at?: string | null;
					opened_at?: string;
					reason: string;
					student_id: string;
				};
				Update: {
					closed_at?: string | null;
					contact_id?: string;
					evaluation_id?: string | null;
					id?: string;
					notified_at?: string | null;
					opened_at?: string;
					reason?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parent_exception_episodes_contact_id_fkey';
						columns: ['contact_id'];
						isOneToOne: false;
						referencedRelation: 'parent_contacts';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_exception_episodes_evaluation_id_fkey';
						columns: ['evaluation_id'];
						isOneToOne: false;
						referencedRelation: 'evaluations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_exception_episodes_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parent_exception_episodes_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_exception_episodes_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			parent_notifications: {
				Row: {
					access_token_hash: string | null;
					contact_id: string | null;
					created_at: string;
					id: string;
					kind: string;
					reasons: string[];
					status: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					access_token_hash?: string | null;
					contact_id?: string | null;
					created_at?: string;
					id?: string;
					kind: string;
					reasons?: string[];
					status: string;
					student_id: string;
				};
				Update: {
					access_token_hash?: string | null;
					contact_id?: string | null;
					created_at?: string;
					id?: string;
					kind?: string;
					reasons?: string[];
					status?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parent_notifications_contact_id_fkey';
						columns: ['contact_id'];
						isOneToOne: false;
						referencedRelation: 'parent_contacts';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_notifications_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parent_notifications_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parent_notifications_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			parental_consent_proofs: {
				Row: {
					account_deleted_at: string;
					consent_given_at: string;
					id: string;
					parent_email_hash: string;
				};
				ComputedFields: never;
				Insert: {
					account_deleted_at?: string;
					consent_given_at: string;
					id?: string;
					parent_email_hash: string;
				};
				Update: {
					account_deleted_at?: string;
					consent_given_at?: string;
					id?: string;
					parent_email_hash?: string;
				};
				Relationships: [];
			};
			parental_consents: {
				Row: {
					consent_given_at: string | null;
					consent_ip: unknown;
					consent_token_hash: string;
					consent_user_agent: string | null;
					created_at: string;
					email_count: number;
					expires_at: string;
					id: string;
					last_email_sent_at: string | null;
					parent_email: string;
					parent_name: string | null;
					status: Database['public']['Enums']['consent_status'];
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					consent_given_at?: string | null;
					consent_ip?: unknown;
					consent_token_hash: string;
					consent_user_agent?: string | null;
					created_at?: string;
					email_count?: number;
					expires_at?: string;
					id?: string;
					last_email_sent_at?: string | null;
					parent_email: string;
					parent_name?: string | null;
					status?: Database['public']['Enums']['consent_status'];
					student_id: string;
					updated_at?: string;
				};
				Update: {
					consent_given_at?: string | null;
					consent_ip?: unknown;
					consent_token_hash?: string;
					consent_user_agent?: string | null;
					created_at?: string;
					email_count?: number;
					expires_at?: string;
					id?: string;
					last_email_sent_at?: string | null;
					parent_email?: string;
					parent_name?: string | null;
					status?: Database['public']['Enums']['consent_status'];
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parental_consents_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parental_consents_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parental_consents_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			parody_evaluations: {
				Row: {
					created_at: string;
					created_by: string | null;
					description: string | null;
					file_name: string;
					file_size: number;
					grade_levels: string[];
					id: string;
					mime_type: string;
					storage_path: string;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					file_name: string;
					file_size: number;
					grade_levels?: string[];
					id?: string;
					mime_type: string;
					storage_path: string;
					title: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					file_name?: string;
					file_size?: number;
					grade_levels?: string[];
					id?: string;
					mime_type?: string;
					storage_path?: string;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'parody_evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'parody_evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'parody_evaluations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			peages_daily_wins: {
				Row: {
					created_at: string;
					played_on: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					played_on: string;
					student_id: string;
				};
				Update: {
					created_at?: string;
					played_on?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'peages_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'peages_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'peages_daily_wins_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			pending_students: {
				Row: {
					activated_at: string | null;
					class_ids: string[] | null;
					created_at: string | null;
					email: string;
					firstname: string;
					grade: string | null;
					id: string;
					is_activated: boolean | null;
					lastname: string;
					parent_email: string | null;
					school_id: string | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					activated_at?: string | null;
					class_ids?: string[] | null;
					created_at?: string | null;
					email: string;
					firstname: string;
					grade?: string | null;
					id?: string;
					is_activated?: boolean | null;
					lastname: string;
					parent_email?: string | null;
					school_id?: string | null;
					updated_at?: string | null;
				};
				Update: {
					activated_at?: string | null;
					class_ids?: string[] | null;
					created_at?: string | null;
					email?: string;
					firstname?: string;
					grade?: string | null;
					id?: string;
					is_activated?: boolean | null;
					lastname?: string;
					parent_email?: string | null;
					school_id?: string | null;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'pending_students_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					}
				];
			};
			polonais_duel_players: {
				Row: {
					duel_id: string;
					joined_at: string;
					player: number;
					student_id: string;
					trap: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					duel_id: string;
					joined_at?: string;
					player: number;
					student_id: string;
					trap?: NonNullable<Json>;
				};
				Update: {
					duel_id?: string;
					joined_at?: string;
					player?: number;
					student_id?: string;
					trap?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'polonais_duel_players_duel_id_fkey';
						columns: ['duel_id'];
						isOneToOne: false;
						referencedRelation: 'polonais_duels';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'polonais_duel_players_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'polonais_duel_players_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'polonais_duel_players_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			polonais_duel_secrets: {
				Row: {
					card: number;
					duel_id: string;
					player: number;
				};
				ComputedFields: never;
				Insert: {
					card: number;
					duel_id: string;
					player: number;
				};
				Update: {
					card?: number;
					duel_id?: string;
					player?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'polonais_duel_secrets_duel_id_fkey';
						columns: ['duel_id'];
						isOneToOne: false;
						referencedRelation: 'polonais_duels';
						referencedColumns: ['id'];
					}
				];
			};
			polonais_duels: {
				Row: {
					created_at: string;
					end_reason: string | null;
					exchanges: NonNullable<Json>;
					expires_at: string;
					finished_at: string | null;
					grid: number[];
					id: string;
					last_move_at: string | null;
					pack: string;
					pending_question: Json | null;
					phase: string;
					school_id: string;
					started_at: string | null;
					status: string;
					turn: number;
					version: number;
					winner: number | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					end_reason?: string | null;
					exchanges?: NonNullable<Json>;
					expires_at?: string;
					finished_at?: string | null;
					grid: number[];
					id?: string;
					last_move_at?: string | null;
					pack?: string;
					pending_question?: Json | null;
					phase?: string;
					school_id: string;
					started_at?: string | null;
					status?: string;
					turn?: number;
					version?: number;
					winner?: number | null;
				};
				Update: {
					created_at?: string;
					end_reason?: string | null;
					exchanges?: NonNullable<Json>;
					expires_at?: string;
					finished_at?: string | null;
					grid?: number[];
					id?: string;
					last_move_at?: string | null;
					pack?: string;
					pending_question?: Json | null;
					phase?: string;
					school_id?: string;
					started_at?: string | null;
					status?: string;
					turn?: number;
					version?: number;
					winner?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'polonais_duels_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					}
				];
			};
			private_lesson_invitations: {
				Row: {
					cancelled_at: string | null;
					claimed_at: string | null;
					class_id: string | null;
					class_name: string | null;
					created_at: string;
					created_by: string | null;
					email_sent_at: string | null;
					expires_at: string;
					firstname: string;
					grade: string;
					id: string;
					parent_email: string;
					school_id: string;
					sent_count: number;
					student_email: string | null;
					student_id: string | null;
					target_class_id: string | null;
					token_hash: string;
					transfer_student_id: string | null;
					used_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					cancelled_at?: string | null;
					claimed_at?: string | null;
					class_id?: string | null;
					class_name?: string | null;
					created_at?: string;
					created_by?: string | null;
					email_sent_at?: string | null;
					expires_at: string;
					firstname: string;
					grade: string;
					id?: string;
					parent_email: string;
					school_id: string;
					sent_count?: number;
					student_email?: string | null;
					student_id?: string | null;
					target_class_id?: string | null;
					token_hash: string;
					transfer_student_id?: string | null;
					used_at?: string | null;
				};
				Update: {
					cancelled_at?: string | null;
					claimed_at?: string | null;
					class_id?: string | null;
					class_name?: string | null;
					created_at?: string;
					created_by?: string | null;
					email_sent_at?: string | null;
					expires_at?: string;
					firstname?: string;
					grade?: string;
					id?: string;
					parent_email?: string;
					school_id?: string;
					sent_count?: number;
					student_email?: string | null;
					student_id?: string | null;
					target_class_id?: string | null;
					token_hash?: string;
					transfer_student_id?: string | null;
					used_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'private_lesson_invitations_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_target_class_id_fkey';
						columns: ['target_class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_transfer_student_id_fkey';
						columns: ['transfer_student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_transfer_student_id_fkey';
						columns: ['transfer_student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_lesson_invitations_transfer_student_id_fkey';
						columns: ['transfer_student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			private_messages: {
				Row: {
					class_id: string | null;
					content: NonNullable<Json>;
					deleted_by_sender: boolean | null;
					edited_at: string | null;
					id: string;
					is_group_message: boolean | null;
					parent_message_id: string | null;
					plain_text: string | null;
					recipient_count: number | null;
					sender_id: string;
					sent_at: string;
					subject: string;
					thread_root_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					class_id?: string | null;
					content: NonNullable<Json>;
					deleted_by_sender?: boolean | null;
					edited_at?: string | null;
					id?: string;
					is_group_message?: boolean | null;
					parent_message_id?: string | null;
					plain_text?: string | null;
					recipient_count?: number | null;
					sender_id: string;
					sent_at?: string;
					subject: string;
					thread_root_id?: string | null;
				};
				Update: {
					class_id?: string | null;
					content?: NonNullable<Json>;
					deleted_by_sender?: boolean | null;
					edited_at?: string | null;
					id?: string;
					is_group_message?: boolean | null;
					parent_message_id?: string | null;
					plain_text?: string | null;
					recipient_count?: number | null;
					sender_id?: string;
					sent_at?: string;
					subject?: string;
					thread_root_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'private_messages_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_messages_parent_message_id_fkey';
						columns: ['parent_message_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'private_messages_sender_id_fkey';
						columns: ['sender_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'private_messages_thread_root_id_fkey';
						columns: ['thread_root_id'];
						isOneToOne: false;
						referencedRelation: 'private_messages';
						referencedColumns: ['id'];
					}
				];
			};
			profiles: {
				Row: {
					age_declaration: string | null;
					age_declared_at: string | null;
					avatar_url: string | null;
					bonus: number;
					class_ids: string[] | null;
					consent_grace_period_ends: string | null;
					consent_granted_at: string | null;
					consent_required: boolean;
					consent_rule_pending: boolean;
					created_at: string;
					email: string;
					firstname: string | null;
					full_name: string | null;
					gidouilles: number;
					google_avatar_url: string | null;
					grade: string | null;
					id: string;
					is_test: boolean;
					lastname: string | null;
					python_settings: Json | null;
					rejection_reason: string | null;
					role: Database['public']['Enums']['user_role'];
					school_id: string | null;
					status: Database['public']['Enums']['user_status'];
					status_changed_at: string | null;
					status_changed_by: string | null;
					updated_at: string;
					vip_cards: NonNullable<Json>;
					vip_cards_history: NonNullable<Json>;
					worn_avatar: string | null;
				};
				ComputedFields: never;
				Insert: {
					age_declaration?: string | null;
					age_declared_at?: string | null;
					avatar_url?: string | null;
					bonus?: number;
					class_ids?: string[] | null;
					consent_grace_period_ends?: string | null;
					consent_granted_at?: string | null;
					consent_required?: boolean;
					consent_rule_pending?: boolean;
					created_at?: string;
					email: string;
					firstname?: string | null;
					full_name?: string | null;
					gidouilles?: number;
					google_avatar_url?: string | null;
					grade?: string | null;
					id: string;
					is_test?: boolean;
					lastname?: string | null;
					python_settings?: Json | null;
					rejection_reason?: string | null;
					role?: Database['public']['Enums']['user_role'];
					school_id?: string | null;
					status?: Database['public']['Enums']['user_status'];
					status_changed_at?: string | null;
					status_changed_by?: string | null;
					updated_at?: string;
					vip_cards?: NonNullable<Json>;
					vip_cards_history?: NonNullable<Json>;
					worn_avatar?: string | null;
				};
				Update: {
					age_declaration?: string | null;
					age_declared_at?: string | null;
					avatar_url?: string | null;
					bonus?: number;
					class_ids?: string[] | null;
					consent_grace_period_ends?: string | null;
					consent_granted_at?: string | null;
					consent_required?: boolean;
					consent_rule_pending?: boolean;
					created_at?: string;
					email?: string;
					firstname?: string | null;
					full_name?: string | null;
					gidouilles?: number;
					google_avatar_url?: string | null;
					grade?: string | null;
					id?: string;
					is_test?: boolean;
					lastname?: string | null;
					python_settings?: Json | null;
					rejection_reason?: string | null;
					role?: Database['public']['Enums']['user_role'];
					school_id?: string | null;
					status?: Database['public']['Enums']['user_status'];
					status_changed_at?: string | null;
					status_changed_by?: string | null;
					updated_at?: string;
					vip_cards?: NonNullable<Json>;
					vip_cards_history?: NonNullable<Json>;
					worn_avatar?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'profiles_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'profiles_status_changed_by_fkey';
						columns: ['status_changed_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'profiles_status_changed_by_fkey';
						columns: ['status_changed_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'profiles_status_changed_by_fkey';
						columns: ['status_changed_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'profiles_worn_avatar_fkey';
						columns: ['id', 'worn_avatar'];
						isOneToOne: false;
						referencedRelation: 'student_avatars';
						referencedColumns: ['student_id', 'avatar_key'];
					}
				];
			};
			python_exercise_assignments: {
				Row: {
					assigned_by: string;
					class_id: string | null;
					created_at: string;
					due_date: string | null;
					exercise_id: string;
					id: string;
					max_attempts: number | null;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_by: string;
					class_id?: string | null;
					created_at?: string;
					due_date?: string | null;
					exercise_id: string;
					id?: string;
					max_attempts?: number | null;
					student_id?: string | null;
				};
				Update: {
					assigned_by?: string;
					class_id?: string | null;
					created_at?: string;
					due_date?: string | null;
					exercise_id?: string;
					id?: string;
					max_attempts?: number | null;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'python_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'python_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_exercise_mastery: {
				Row: {
					exercise_id: string;
					id: string;
					status: string;
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					exercise_id: string;
					id?: string;
					status: string;
					student_id: string;
					updated_at?: string;
				};
				Update: {
					exercise_id?: string;
					id?: string;
					status?: string;
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'python_exercise_mastery_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'python_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_exercise_submissions: {
				Row: {
					assignment_id: string | null;
					attempt_number: number;
					code: string;
					created_at: string;
					execution_time_ms: number | null;
					exercise_id: string;
					id: string;
					is_correct: boolean;
					student_id: string;
					validation_result: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					assignment_id?: string | null;
					attempt_number: number;
					code: string;
					created_at?: string;
					execution_time_ms?: number | null;
					exercise_id: string;
					id?: string;
					is_correct: boolean;
					student_id: string;
					validation_result: NonNullable<Json>;
				};
				Update: {
					assignment_id?: string | null;
					attempt_number?: number;
					code?: string;
					created_at?: string;
					execution_time_ms?: number | null;
					exercise_id?: string;
					id?: string;
					is_correct?: boolean;
					student_id?: string;
					validation_result?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'python_exercise_submissions_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'python_exercise_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_submissions_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'python_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_submissions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercise_submissions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercise_submissions_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_exercises: {
				Row: {
					author_id: string;
					created_at: string;
					description: string | null;
					id: string;
					instructions: string | null;
					is_public: boolean | null;
					level: string;
					solution_code: string;
					source: string | null;
					starter_code: string | null;
					title: string;
					updated_at: string;
					validation_config: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					author_id: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					instructions?: string | null;
					is_public?: boolean | null;
					level?: string;
					solution_code: string;
					source?: string | null;
					starter_code?: string | null;
					title: string;
					updated_at?: string;
					validation_config: NonNullable<Json>;
				};
				Update: {
					author_id?: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					instructions?: string | null;
					is_public?: boolean | null;
					level?: string;
					solution_code?: string;
					source?: string | null;
					starter_code?: string | null;
					title?: string;
					updated_at?: string;
					validation_config?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'python_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_exercises_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_file_assignments: {
				Row: {
					assigned_at: string;
					assigned_by: string;
					class_id: string;
					due_date: string | null;
					file_id: string;
					id: string;
					instructions: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by: string;
					class_id: string;
					due_date?: string | null;
					file_id: string;
					id?: string;
					instructions?: string | null;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string;
					class_id?: string;
					due_date?: string | null;
					file_id?: string;
					id?: string;
					instructions?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'python_file_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_file_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_file_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_file_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_file_assignments_file_id_fkey';
						columns: ['file_id'];
						isOneToOne: false;
						referencedRelation: 'python_files';
						referencedColumns: ['id'];
					}
				];
			};
			python_files: {
				Row: {
					code: string;
					created_at: string;
					description: string | null;
					id: string;
					is_public: boolean | null;
					owner_id: string;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					code: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					is_public?: boolean | null;
					owner_id: string;
					title: string;
					updated_at?: string;
				};
				Update: {
					code?: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					is_public?: boolean | null;
					owner_id?: string;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'python_files_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_files_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_files_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_notebook_assignments: {
				Row: {
					class_id: string;
					created_at: string;
					id: string;
					notebook_id: string;
					readonly: boolean | null;
					shared_by: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					id?: string;
					notebook_id: string;
					readonly?: boolean | null;
					shared_by: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					id?: string;
					notebook_id?: string;
					readonly?: boolean | null;
					shared_by?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'python_notebook_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebook_assignments_notebook_id_fkey';
						columns: ['notebook_id'];
						isOneToOne: false;
						referencedRelation: 'python_notebooks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebook_assignments_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_notebook_assignments_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebook_assignments_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_notebook_checkpoint_runs: {
				Row: {
					attempt_count: number;
					cell_id: string;
					error_message: string | null;
					first_attempted_at: string | null;
					hint_revealed: boolean;
					notebook_id: string;
					ran_at: string;
					status: string;
					succeeded_at: string | null;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					attempt_count?: number;
					cell_id: string;
					error_message?: string | null;
					first_attempted_at?: string | null;
					hint_revealed?: boolean;
					notebook_id: string;
					ran_at?: string;
					status: string;
					succeeded_at?: string | null;
					user_id: string;
				};
				Update: {
					attempt_count?: number;
					cell_id?: string;
					error_message?: string | null;
					first_attempted_at?: string | null;
					hint_revealed?: boolean;
					notebook_id?: string;
					ran_at?: string;
					status?: string;
					succeeded_at?: string | null;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'python_notebook_checkpoint_runs_notebook_id_fkey';
						columns: ['notebook_id'];
						isOneToOne: false;
						referencedRelation: 'python_notebooks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebook_checkpoint_runs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_notebook_checkpoint_runs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebook_checkpoint_runs_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			python_notebooks: {
				Row: {
					author_id: string;
					content: NonNullable<Json>;
					created_at: string;
					description: string | null;
					id: string;
					is_public: boolean | null;
					is_template: boolean;
					source_notebook_id: string | null;
					template_category: string | null;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					author_id: string;
					content: NonNullable<Json>;
					created_at?: string;
					description?: string | null;
					id?: string;
					is_public?: boolean | null;
					is_template?: boolean;
					source_notebook_id?: string | null;
					template_category?: string | null;
					title: string;
					updated_at?: string;
				};
				Update: {
					author_id?: string;
					content?: NonNullable<Json>;
					created_at?: string;
					description?: string | null;
					id?: string;
					is_public?: boolean | null;
					is_template?: boolean;
					source_notebook_id?: string | null;
					template_category?: string | null;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'python_notebooks_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_notebooks_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'python_notebooks_author_id_fkey';
						columns: ['author_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'python_notebooks_source_notebook_id_fkey';
						columns: ['source_notebook_id'];
						isOneToOne: false;
						referencedRelation: 'python_notebooks';
						referencedColumns: ['id'];
					}
				];
			};
			question_template_points: {
				Row: {
					created_at: string;
					point_id: string;
					template_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					point_id: string;
					template_id: string;
				};
				Update: {
					created_at?: string;
					point_id?: string;
					template_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'question_template_points_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'question_template_points_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			question_template_reviews: {
				Row: {
					comment: string;
					reviewed_at: string;
					reviewed_by: string | null;
					template_id: string;
					verdict: string;
				};
				ComputedFields: never;
				Insert: {
					comment?: string;
					reviewed_at?: string;
					reviewed_by?: string | null;
					template_id: string;
					verdict: string;
				};
				Update: {
					comment?: string;
					reviewed_at?: string;
					reviewed_by?: string | null;
					template_id?: string;
					verdict?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'question_template_reviews_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: true;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			question_templates: {
				Row: {
					classification_node_id: string | null;
					created_at: string | null;
					created_by: string | null;
					default_display_options: Json | null;
					delay: number | null;
					description: string | null;
					exercise_instruction: string | null;
					grades: string[];
					id: string;
					level: number;
					options: Json | null;
					precision: Json | null;
					shared: Json | null;
					status: string;
					test_specs: Json | null;
					title: string;
					type: string;
					updated_at: string | null;
					variations: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					classification_node_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					default_display_options?: Json | null;
					delay?: number | null;
					description?: string | null;
					exercise_instruction?: string | null;
					grades: string[];
					id?: string;
					level: number;
					options?: Json | null;
					precision?: Json | null;
					shared?: Json | null;
					status: string;
					test_specs?: Json | null;
					title: string;
					type: string;
					updated_at?: string | null;
					variations: NonNullable<Json>;
				};
				Update: {
					classification_node_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					default_display_options?: Json | null;
					delay?: number | null;
					description?: string | null;
					exercise_instruction?: string | null;
					grades?: string[];
					id?: string;
					level?: number;
					options?: Json | null;
					precision?: Json | null;
					shared?: Json | null;
					status?: string;
					test_specs?: Json | null;
					title?: string;
					type?: string;
					updated_at?: string | null;
					variations?: NonNullable<Json>;
				};
				Relationships: [
					{
						foreignKeyName: 'question_templates_classification_node_id_fkey';
						columns: ['classification_node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'question_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'question_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'question_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			rag_chunks: {
				Row: {
					chunk_index: number;
					content: string;
					document_id: string;
					embedding: string | null;
					id: string;
					metadata: Json | null;
					search_vector: unknown;
				};
				ComputedFields: never;
				Insert: {
					chunk_index: number;
					content: string;
					document_id: string;
					embedding?: string | null;
					id?: string;
					metadata?: Json | null;
					search_vector?: never;
				};
				Update: {
					chunk_index?: number;
					content?: string;
					document_id?: string;
					embedding?: string | null;
					id?: string;
					metadata?: Json | null;
					search_vector?: never;
				};
				Relationships: [
					{
						foreignKeyName: 'rag_chunks_document_id_fkey';
						columns: ['document_id'];
						isOneToOne: false;
						referencedRelation: 'rag_documents';
						referencedColumns: ['id'];
					}
				];
			};
			rag_documents: {
				Row: {
					content: string;
					content_hash: string;
					created_at: string;
					enabled_for_rag: boolean | null;
					grades: string[] | null;
					id: string;
					metadata: Json | null;
					source_id: string | null;
					source_type: string;
					teacher_id: string | null;
					title: string;
					topics: string[] | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					content: string;
					content_hash: string;
					created_at?: string;
					enabled_for_rag?: boolean | null;
					grades?: string[] | null;
					id?: string;
					metadata?: Json | null;
					source_id?: string | null;
					source_type: string;
					teacher_id?: string | null;
					title: string;
					topics?: string[] | null;
					updated_at?: string;
				};
				Update: {
					content?: string;
					content_hash?: string;
					created_at?: string;
					enabled_for_rag?: boolean | null;
					grades?: string[] | null;
					id?: string;
					metadata?: Json | null;
					source_id?: string | null;
					source_type?: string;
					teacher_id?: string | null;
					title?: string;
					topics?: string[] | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'rag_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'rag_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'rag_documents_teacher_id_fkey';
						columns: ['teacher_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			rate_limits: {
				Row: {
					count: number;
					created_at: string | null;
					expires_at: string;
					id: string;
					key: string;
				};
				ComputedFields: never;
				Insert: {
					count?: number;
					created_at?: string | null;
					expires_at: string;
					id?: string;
					key: string;
				};
				Update: {
					count?: number;
					created_at?: string | null;
					expires_at?: string;
					id?: string;
					key?: string;
				};
				Relationships: [];
			};
			resource_tags: {
				Row: {
					created_at: string;
					resource_id: string;
					resource_kind: string;
					tag_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					resource_id: string;
					resource_kind: string;
					tag_id: string;
				};
				Update: {
					created_at?: string;
					resource_id?: string;
					resource_kind?: string;
					tag_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'resource_tags_tag_id_fkey';
						columns: ['tag_id'];
						isOneToOne: false;
						referencedRelation: 'tags';
						referencedColumns: ['id'];
					}
				];
			};
			reward_events: {
				Row: {
					amount: number | null;
					class_id: string | null;
					counterpart_id: string | null;
					created_at: string;
					created_by: string | null;
					description: string;
					event_type: Database['public']['Enums']['reward_event_type'];
					id: string;
					item_name: string | null;
					metadata: Json | null;
					reward_type: Database['public']['Enums']['reward_type'];
					source_id: string | null;
					source_table: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					amount?: number | null;
					class_id?: string | null;
					counterpart_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					description: string;
					event_type: Database['public']['Enums']['reward_event_type'];
					id?: string;
					item_name?: string | null;
					metadata?: Json | null;
					reward_type: Database['public']['Enums']['reward_type'];
					source_id?: string | null;
					source_table: string;
					student_id: string;
				};
				Update: {
					amount?: number | null;
					class_id?: string | null;
					counterpart_id?: string | null;
					created_at?: string;
					created_by?: string | null;
					description?: string;
					event_type?: Database['public']['Enums']['reward_event_type'];
					id?: string;
					item_name?: string | null;
					metadata?: Json | null;
					reward_type?: Database['public']['Enums']['reward_type'];
					source_id?: string | null;
					source_table?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'reward_events_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'reward_events_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'reward_events_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'reward_events_counterpart_id_fkey';
						columns: ['counterpart_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'reward_events_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'reward_events_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'reward_events_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'reward_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'reward_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'reward_events_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			riddle_assignments: {
				Row: {
					assigned_at: string;
					assigned_by: string;
					class_id: string | null;
					id: string;
					riddle_id: string;
					student_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by: string;
					class_id?: string | null;
					id?: string;
					riddle_id: string;
					student_id?: string | null;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string;
					class_id?: string | null;
					id?: string;
					riddle_id?: string;
					student_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'riddle_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_assignments_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_assignments_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_stats';
						referencedColumns: ['riddle_id'];
					},
					{
						foreignKeyName: 'riddle_assignments_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			riddle_attempts: {
				Row: {
					attempt_number: number;
					created_at: string;
					gidouilles_awarded: number;
					id: string;
					is_correct: boolean | null;
					riddle_id: string;
					student_id: string;
					submitted_answer: NonNullable<Json>;
					validated_at: string | null;
					validated_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					attempt_number: number;
					created_at?: string;
					gidouilles_awarded?: number;
					id?: string;
					is_correct?: boolean | null;
					riddle_id: string;
					student_id: string;
					submitted_answer: NonNullable<Json>;
					validated_at?: string | null;
					validated_by?: string | null;
				};
				Update: {
					attempt_number?: number;
					created_at?: string;
					gidouilles_awarded?: number;
					id?: string;
					is_correct?: boolean | null;
					riddle_id?: string;
					student_id?: string;
					submitted_answer?: NonNullable<Json>;
					validated_at?: string | null;
					validated_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'riddle_attempts_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_stats';
						referencedColumns: ['riddle_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_validated_by_fkey';
						columns: ['validated_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_validated_by_fkey';
						columns: ['validated_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_attempts_validated_by_fkey';
						columns: ['validated_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			riddle_of_the_day: {
				Row: {
					auto_selected: boolean;
					created_at: string;
					date: string;
					id: string;
					riddle_id: string;
					selected_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					auto_selected?: boolean;
					created_at?: string;
					date: string;
					id?: string;
					riddle_id: string;
					selected_by?: string | null;
				};
				Update: {
					auto_selected?: boolean;
					created_at?: string;
					date?: string;
					id?: string;
					riddle_id?: string;
					selected_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'riddle_of_the_day_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_stats';
						referencedColumns: ['riddle_id'];
					},
					{
						foreignKeyName: 'riddle_of_the_day_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_of_the_day_selected_by_fkey';
						columns: ['selected_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_of_the_day_selected_by_fkey';
						columns: ['selected_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_of_the_day_selected_by_fkey';
						columns: ['selected_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			riddle_solutions: {
				Row: {
					answer: Json | null;
					correction: string;
					riddle_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					answer?: Json | null;
					correction?: string;
					riddle_id: string;
					updated_at?: string;
				};
				Update: {
					answer?: Json | null;
					correction?: string;
					riddle_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'riddle_solutions_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_stats';
						referencedColumns: ['riddle_id'];
					},
					{
						foreignKeyName: 'riddle_solutions_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: true;
						referencedRelation: 'riddles';
						referencedColumns: ['id'];
					}
				];
			};
			riddles: {
				Row: {
					created_at: string;
					created_by: string;
					difficulty: number;
					genre: string | null;
					id: string;
					image_url: string | null;
					riddle_number: number;
					statement: string;
					status: string;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by: string;
					difficulty: number;
					genre?: string | null;
					id?: string;
					image_url?: string | null;
					riddle_number?: number;
					statement: string;
					status?: string;
					title: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					created_by?: string;
					difficulty?: number;
					genre?: string | null;
					id?: string;
					image_url?: string | null;
					riddle_number?: number;
					statement?: string;
					status?: string;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			school_holidays: {
				Row: {
					created_at: string | null;
					end_date: string;
					id: string;
					name: string;
					school_year_id: string;
					start_date: string;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					end_date: string;
					id?: string;
					name: string;
					school_year_id: string;
					start_date: string;
					updated_at?: string | null;
				};
				Update: {
					created_at?: string | null;
					end_date?: string;
					id?: string;
					name?: string;
					school_year_id?: string;
					start_date?: string;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'school_holidays_school_year_id_fkey';
						columns: ['school_year_id'];
						isOneToOne: false;
						referencedRelation: 'school_years';
						referencedColumns: ['id'];
					}
				];
			};
			school_year_closures: {
				Row: {
					class_ids: string[];
					class_member_ids: string[];
					closed_at: string;
					closed_by: string | null;
					school_year_id: string;
				};
				ComputedFields: never;
				Insert: {
					class_ids: string[];
					class_member_ids: string[];
					closed_at?: string;
					closed_by?: string | null;
					school_year_id: string;
				};
				Update: {
					class_ids?: string[];
					class_member_ids?: string[];
					closed_at?: string;
					closed_by?: string | null;
					school_year_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'school_year_closures_closed_by_fkey';
						columns: ['closed_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'school_year_closures_closed_by_fkey';
						columns: ['closed_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'school_year_closures_closed_by_fkey';
						columns: ['closed_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'school_year_closures_school_year_id_fkey';
						columns: ['school_year_id'];
						isOneToOne: true;
						referencedRelation: 'school_years';
						referencedColumns: ['id'];
					}
				];
			};
			school_years: {
				Row: {
					created_at: string | null;
					end_date: string;
					id: string;
					is_active: boolean | null;
					metadata: Json | null;
					name: string;
					purge_after: string | null;
					school_id: string;
					start_date: string;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					end_date: string;
					id?: string;
					is_active?: boolean | null;
					metadata?: Json | null;
					name: string;
					purge_after?: never;
					school_id: string;
					start_date: string;
					updated_at?: string | null;
				};
				Update: {
					created_at?: string | null;
					end_date?: string;
					id?: string;
					is_active?: boolean | null;
					metadata?: Json | null;
					name?: string;
					purge_after?: never;
					school_id?: string;
					start_date?: string;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'school_years_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					}
				];
			};
			schools: {
				Row: {
					address: string | null;
					city: string;
					country: string;
					created_at: string | null;
					id: string;
					is_active: boolean | null;
					is_private_lessons: boolean;
					logo_url: string | null;
					name: string;
					timetable: Json | null;
					timezone: string;
					uai: string | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					address?: string | null;
					city: string;
					country: string;
					created_at?: string | null;
					id?: string;
					is_active?: boolean | null;
					is_private_lessons?: boolean;
					logo_url?: string | null;
					name: string;
					timetable?: Json | null;
					timezone?: string;
					uai?: string | null;
					updated_at?: string | null;
				};
				Update: {
					address?: string | null;
					city?: string;
					country?: string;
					created_at?: string | null;
					id?: string;
					is_active?: boolean | null;
					is_private_lessons?: boolean;
					logo_url?: string | null;
					name?: string;
					timetable?: Json | null;
					timezone?: string;
					uai?: string | null;
					updated_at?: string | null;
				};
				Relationships: [];
			};
			series: {
				Row: {
					created_at: string;
					created_by: string;
					description: string | null;
					grade: string;
					group_name: string | null;
					id: string;
					items: NonNullable<Json>;
					notion_node_id: string | null;
					part_name: string | null;
					series_type: string | null;
					title: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by: string;
					description?: string | null;
					grade: string;
					group_name?: string | null;
					id?: string;
					items: NonNullable<Json>;
					notion_node_id?: string | null;
					part_name?: string | null;
					series_type?: string | null;
					title: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					created_by?: string;
					description?: string | null;
					grade?: string;
					group_name?: string | null;
					id?: string;
					items?: NonNullable<Json>;
					notion_node_id?: string | null;
					part_name?: string | null;
					series_type?: string | null;
					title?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'series_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_notion_node_id_fkey';
						columns: ['notion_node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					}
				];
			};
			series_assignment_runs: {
				Row: {
					assignment_id: string;
					correct_answers: number;
					created_at: string;
					id: string;
					missed_template_ids: string[];
					student_id: string;
					total_questions: number;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					correct_answers: number;
					created_at?: string;
					id?: string;
					missed_template_ids?: string[];
					student_id: string;
					total_questions: number;
				};
				Update: {
					assignment_id?: string;
					correct_answers?: number;
					created_at?: string;
					id?: string;
					missed_template_ids?: string[];
					student_id?: string;
					total_questions?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'series_assignment_runs_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'series_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_assignment_runs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_assignment_runs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_assignment_runs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			series_assignments: {
				Row: {
					assigned_by: string;
					created_at: string;
					due_date: string | null;
					id: string;
					note: string | null;
					series_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					assigned_by: string;
					created_at?: string;
					due_date?: string | null;
					id?: string;
					note?: string | null;
					series_id: string;
					student_id: string;
				};
				Update: {
					assigned_by?: string;
					created_at?: string;
					due_date?: string | null;
					id?: string;
					note?: string | null;
					series_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'series_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_assignments_series_id_fkey';
						columns: ['series_id'];
						isOneToOne: false;
						referencedRelation: 'series';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'series_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'series_assignments_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			server_cache: {
				Row: {
					created_at: string | null;
					expires_at: string;
					key: string;
					value: NonNullable<Json>;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					expires_at: string;
					key: string;
					value: NonNullable<Json>;
				};
				Update: {
					created_at?: string | null;
					expires_at?: string;
					key?: string;
					value?: NonNullable<Json>;
				};
				Relationships: [];
			};
			shared_coursework: {
				Row: {
					category_id: string | null;
					class_id: string;
					course_name: string | null;
					coursework_id: string;
					created_at: string;
					description_override: string | null;
					display_order: number;
					id: string;
					shared_by: string;
					teacher_name: string | null;
					topic_id: string | null;
					updated_at: string;
					visible: boolean;
				};
				ComputedFields: never;
				Insert: {
					category_id?: string | null;
					class_id: string;
					course_name?: string | null;
					coursework_id: string;
					created_at?: string;
					description_override?: string | null;
					display_order?: number;
					id?: string;
					shared_by: string;
					teacher_name?: string | null;
					topic_id?: string | null;
					updated_at?: string;
					visible?: boolean;
				};
				Update: {
					category_id?: string | null;
					class_id?: string;
					course_name?: string | null;
					coursework_id?: string;
					created_at?: string;
					description_override?: string | null;
					display_order?: number;
					id?: string;
					shared_by?: string;
					teacher_name?: string | null;
					topic_id?: string | null;
					updated_at?: string;
					visible?: boolean;
				};
				Relationships: [
					{
						foreignKeyName: 'shared_coursework_category_id_fkey';
						columns: ['category_id'];
						isOneToOne: false;
						referencedRelation: 'coursework_categories';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_coursework_id_fkey';
						columns: ['coursework_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_coursework';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_coursework_id_fkey';
						columns: ['coursework_id'];
						isOneToOne: false;
						referencedRelation: 'student_coursework_view';
						referencedColumns: ['coursework_id'];
					},
					{
						foreignKeyName: 'shared_coursework_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'shared_coursework_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'shared_coursework_topic_id_fkey';
						columns: ['topic_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_topics';
						referencedColumns: ['id'];
					}
				];
			};
			shared_coursework_students: {
				Row: {
					created_at: string;
					id: string;
					shared_coursework_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					shared_coursework_id: string;
					student_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					shared_coursework_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'shared_coursework_students_shared_coursework_id_fkey';
						columns: ['shared_coursework_id'];
						isOneToOne: false;
						referencedRelation: 'shared_coursework';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_students_shared_coursework_id_fkey';
						columns: ['shared_coursework_id'];
						isOneToOne: false;
						referencedRelation: 'student_coursework_view';
						referencedColumns: ['shared_coursework_id'];
					},
					{
						foreignKeyName: 'shared_coursework_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'shared_coursework_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			shared_materials: {
				Row: {
					category_id: string | null;
					class_id: string;
					course_name: string | null;
					created_at: string;
					description_override: string | null;
					id: string;
					material_id: string;
					shared_by: string;
					teacher_name: string | null;
					topic_id: string | null;
					updated_at: string;
					visible: boolean;
				};
				ComputedFields: never;
				Insert: {
					category_id?: string | null;
					class_id: string;
					course_name?: string | null;
					created_at?: string;
					description_override?: string | null;
					id?: string;
					material_id: string;
					shared_by: string;
					teacher_name?: string | null;
					topic_id?: string | null;
					updated_at?: string;
					visible?: boolean;
				};
				Update: {
					category_id?: string | null;
					class_id?: string;
					course_name?: string | null;
					created_at?: string;
					description_override?: string | null;
					id?: string;
					material_id?: string;
					shared_by?: string;
					teacher_name?: string | null;
					topic_id?: string | null;
					updated_at?: string;
					visible?: boolean;
				};
				Relationships: [
					{
						foreignKeyName: 'shared_materials_category_id_fkey';
						columns: ['category_id'];
						isOneToOne: false;
						referencedRelation: 'coursework_categories';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_materials_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_materials_material_id_fkey';
						columns: ['material_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_materials';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_materials_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'shared_materials_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_materials_shared_by_fkey';
						columns: ['shared_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'shared_materials_topic_id_fkey';
						columns: ['topic_id'];
						isOneToOne: false;
						referencedRelation: 'google_classroom_topics';
						referencedColumns: ['id'];
					}
				];
			};
			short_links: {
				Row: {
					code: string;
					created_at: string;
					created_by: string | null;
					target: string;
					target_hash: string;
				};
				ComputedFields: never;
				Insert: {
					code: string;
					created_at?: string;
					created_by?: string | null;
					target: string;
					target_hash: string;
				};
				Update: {
					code?: string;
					created_at?: string;
					created_by?: string | null;
					target?: string;
					target_hash?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'short_links_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'short_links_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'short_links_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			skill_attempts: {
				Row: {
					allotted_ms: number | null;
					answer_parts: string[] | null;
					answered_as_choice: boolean;
					code: string | null;
					created_at: string;
					end_reason: string | null;
					grade: number | null;
					id: string;
					observable_id: string | null;
					part_verdicts: boolean[] | null;
					phase_blocage: string | null;
					place: string | null;
					response_ms: number | null;
					seed: number | null;
					source: string;
					source_ref: string | null;
					student_id: string;
					success: boolean | null;
					task_id: string | null;
					template_id: string | null;
					with_help: boolean;
				};
				ComputedFields: never;
				Insert: {
					allotted_ms?: number | null;
					answer_parts?: string[] | null;
					answered_as_choice?: boolean;
					code?: string | null;
					created_at?: string;
					end_reason?: string | null;
					grade?: number | null;
					id?: string;
					observable_id?: string | null;
					part_verdicts?: boolean[] | null;
					phase_blocage?: string | null;
					place?: string | null;
					response_ms?: number | null;
					seed?: number | null;
					source: string;
					source_ref?: string | null;
					student_id: string;
					success?: boolean | null;
					task_id?: string | null;
					template_id?: string | null;
					with_help?: boolean;
				};
				Update: {
					allotted_ms?: number | null;
					answer_parts?: string[] | null;
					answered_as_choice?: boolean;
					code?: string | null;
					created_at?: string;
					end_reason?: string | null;
					grade?: number | null;
					id?: string;
					observable_id?: string | null;
					part_verdicts?: boolean[] | null;
					phase_blocage?: string | null;
					place?: string | null;
					response_ms?: number | null;
					seed?: number | null;
					source?: string;
					source_ref?: string | null;
					student_id?: string;
					success?: boolean | null;
					task_id?: string | null;
					template_id?: string | null;
					with_help?: boolean;
				};
				Relationships: [
					{
						foreignKeyName: 'skill_attempts_observable_id_fkey';
						columns: ['observable_id'];
						isOneToOne: false;
						referencedRelation: 'observables';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'skill_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'skill_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'skill_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'skill_attempts_task_id_fkey';
						columns: ['task_id'];
						isOneToOne: false;
						referencedRelation: 'evaluation_tasks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'skill_attempts_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			source_types: {
				Row: {
					archived_at: string | null;
					created_at: string;
					id: string;
					name: string;
					position: number;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					created_at?: string;
					id?: string;
					name: string;
					position?: number;
				};
				Update: {
					archived_at?: string | null;
					created_at?: string;
					id?: string;
					name?: string;
					position?: number;
				};
				Relationships: [];
			};
			srs_anti_fraud_flags: {
				Row: {
					capacity_point_id: string | null;
					created_at: string;
					details: NonNullable<Json>;
					flag_type: string;
					id: string;
					resolved: boolean;
					resolved_at: string | null;
					resolved_by: string | null;
					sample_size: number;
					score: number;
					severity: number;
					student_id: string;
					window_end: string;
					window_start: string;
				};
				ComputedFields: never;
				Insert: {
					capacity_point_id?: string | null;
					created_at?: string;
					details?: NonNullable<Json>;
					flag_type: string;
					id?: string;
					resolved?: boolean;
					resolved_at?: string | null;
					resolved_by?: string | null;
					sample_size: number;
					score: number;
					severity: number;
					student_id: string;
					window_end: string;
					window_start: string;
				};
				Update: {
					capacity_point_id?: string | null;
					created_at?: string;
					details?: NonNullable<Json>;
					flag_type?: string;
					id?: string;
					resolved?: boolean;
					resolved_at?: string | null;
					resolved_by?: string | null;
					sample_size?: number;
					score?: number;
					severity?: number;
					student_id?: string;
					window_end?: string;
					window_start?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_anti_fraud_flags_capacity_point_id_fkey';
						columns: ['capacity_point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_resolved_by_fkey';
						columns: ['resolved_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_anti_fraud_flags_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			srs_card_stats: {
				Row: {
					card_reference_id: string;
					card_reference_type: string;
					created_at: string;
					difficulty: number;
					id: string;
					last_review: string | null;
					next_review: string;
					review_history: NonNullable<Json>;
					stability: number;
					state: string;
					total_reviews: number;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					card_reference_id: string;
					card_reference_type: string;
					created_at?: string;
					difficulty?: number;
					id?: string;
					last_review?: string | null;
					next_review?: string;
					review_history?: NonNullable<Json>;
					stability?: number;
					state?: string;
					total_reviews?: number;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					card_reference_id?: string;
					card_reference_type?: string;
					created_at?: string;
					difficulty?: number;
					id?: string;
					last_review?: string | null;
					next_review?: string;
					review_history?: NonNullable<Json>;
					stability?: number;
					state?: string;
					total_reviews?: number;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_card_stats_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_card_stats_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_card_stats_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			srs_cards: {
				Row: {
					back_content: string | null;
					card_type: string;
					created_at: string;
					deck_id: string;
					front_content: string | null;
					id: string;
					section_id: string | null;
					template_id: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					back_content?: string | null;
					card_type: string;
					created_at?: string;
					deck_id: string;
					front_content?: string | null;
					id?: string;
					section_id?: string | null;
					template_id?: string | null;
					updated_at?: string;
				};
				Update: {
					back_content?: string | null;
					card_type?: string;
					created_at?: string;
					deck_id?: string;
					front_content?: string | null;
					id?: string;
					section_id?: string | null;
					template_id?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_cards_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'srs_cards_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_cards_section_id_fkey';
						columns: ['section_id'];
						isOneToOne: false;
						referencedRelation: 'srs_deck_sections';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_cards_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'question_templates';
						referencedColumns: ['id'];
					}
				];
			};
			srs_deck_assignments: {
				Row: {
					assigned_at: string;
					assigned_by: string;
					assigned_to: string;
					assignment_type: string;
					id: string;
					source_deck_id: string;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					assigned_by: string;
					assigned_to: string;
					assignment_type: string;
					id?: string;
					source_deck_id: string;
				};
				Update: {
					assigned_at?: string;
					assigned_by?: string;
					assigned_to?: string;
					assignment_type?: string;
					id?: string;
					source_deck_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_deck_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_deck_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_deck_assignments_assigned_by_fkey';
						columns: ['assigned_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_deck_assignments_source_deck_id_fkey';
						columns: ['source_deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'srs_deck_assignments_source_deck_id_fkey';
						columns: ['source_deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					}
				];
			};
			srs_deck_sections: {
				Row: {
					created_at: string;
					deck_id: string;
					description: string | null;
					display_order: number;
					id: string;
					name: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					deck_id: string;
					description?: string | null;
					display_order?: number;
					id?: string;
					name: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					deck_id?: string;
					description?: string | null;
					display_order?: number;
					id?: string;
					name?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_deck_sections_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'srs_deck_sections_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					}
				];
			};
			srs_decks: {
				Row: {
					config: NonNullable<Json>;
					created_at: string;
					deck_type: string;
					description: string | null;
					id: string;
					is_assigned: boolean;
					is_auto_managed: boolean;
					name: string;
					owner_id: string;
					source_deck_id: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					config?: NonNullable<Json>;
					created_at?: string;
					deck_type: string;
					description?: string | null;
					id?: string;
					is_assigned?: boolean;
					is_auto_managed?: boolean;
					name: string;
					owner_id: string;
					source_deck_id?: string | null;
					updated_at?: string;
				};
				Update: {
					config?: NonNullable<Json>;
					created_at?: string;
					deck_type?: string;
					description?: string | null;
					id?: string;
					is_assigned?: boolean;
					is_auto_managed?: boolean;
					name?: string;
					owner_id?: string;
					source_deck_id?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_decks_source_deck_id_fkey';
						columns: ['source_deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'srs_decks_source_deck_id_fkey';
						columns: ['source_deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					}
				];
			};
			srs_review_sessions: {
				Row: {
					average_time: number;
					cards_reviewed: number;
					completed_at: string | null;
					correct_count: number;
					deck_id: string;
					id: string;
					started_at: string;
					total_time: number;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					average_time?: number;
					cards_reviewed?: number;
					completed_at?: string | null;
					correct_count?: number;
					deck_id: string;
					id?: string;
					started_at?: string;
					total_time?: number;
					user_id: string;
				};
				Update: {
					average_time?: number;
					cards_reviewed?: number;
					completed_at?: string | null;
					correct_count?: number;
					deck_id?: string;
					id?: string;
					started_at?: string;
					total_time?: number;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'srs_review_sessions_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'deck_stats_view';
						referencedColumns: ['deck_id'];
					},
					{
						foreignKeyName: 'srs_review_sessions_deck_id_fkey';
						columns: ['deck_id'];
						isOneToOne: false;
						referencedRelation: 'srs_decks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_review_sessions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_review_sessions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_review_sessions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_achievements: {
				Row: {
					achievement_id: string;
					context_data: Json | null;
					gidouilles_awarded: number;
					id: string;
					points_awarded: number;
					student_id: string;
					unlock_reason: string | null;
					unlocked_at: string;
					unlocked_by: string | null;
				};
				ComputedFields: never;
				Insert: {
					achievement_id: string;
					context_data?: Json | null;
					gidouilles_awarded?: number;
					id?: string;
					points_awarded?: number;
					student_id: string;
					unlock_reason?: string | null;
					unlocked_at?: string;
					unlocked_by?: string | null;
				};
				Update: {
					achievement_id?: string;
					context_data?: Json | null;
					gidouilles_awarded?: number;
					id?: string;
					points_awarded?: number;
					student_id?: string;
					unlock_reason?: string | null;
					unlocked_at?: string;
					unlocked_by?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_achievements_achievement_id_fkey';
						columns: ['achievement_id'];
						isOneToOne: false;
						referencedRelation: 'achievements';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_achievements_unlocked_by_fkey';
						columns: ['unlocked_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_achievements_unlocked_by_fkey';
						columns: ['unlocked_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_achievements_unlocked_by_fkey';
						columns: ['unlocked_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_avatars: {
				Row: {
					avatar_key: string;
					price_paid: number;
					purchased_at: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					avatar_key: string;
					price_paid: number;
					purchased_at?: string;
					student_id: string;
				};
				Update: {
					avatar_key?: string;
					price_paid?: number;
					purchased_at?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_avatars_avatar_key_fkey';
						columns: ['avatar_key'];
						isOneToOne: false;
						referencedRelation: 'avatar_catalog';
						referencedColumns: ['key'];
					},
					{
						foreignKeyName: 'student_avatars_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_avatars_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_avatars_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_beasts: {
				Row: {
					appeared_at: string;
					beast_key: string;
					defeated_at: string | null;
					hp: number;
					id: string;
					kind: string;
					leaves_at: string | null;
					max_hp: number;
					point_id: string | null;
					province: string;
					rewarded_gidouilles: number | null;
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					appeared_at?: string;
					beast_key: string;
					defeated_at?: string | null;
					hp: number;
					id?: string;
					kind: string;
					leaves_at?: string | null;
					max_hp: number;
					point_id?: string | null;
					province: string;
					rewarded_gidouilles?: number | null;
					student_id: string;
					updated_at?: string;
				};
				Update: {
					appeared_at?: string;
					beast_key?: string;
					defeated_at?: string | null;
					hp?: number;
					id?: string;
					kind?: string;
					leaves_at?: string | null;
					max_hp?: number;
					point_id?: string | null;
					province?: string;
					rewarded_gidouilles?: number | null;
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_beasts_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_beasts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_beasts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_beasts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_buddies: {
				Row: {
					change_count: number;
					choice_reminder_dismissed_at: string | null;
					chosen_at: string | null;
					constance_days_this_week: number;
					constance_week_start: string | null;
					created_at: string;
					current_streak: number;
					equipped_skin_id: string | null;
					last_activity_date: string | null;
					last_xp_date: string | null;
					level: number;
					longest_streak: number;
					palotin_type: string;
					student_id: string;
					themes_explored: string[];
					updated_at: string;
					xp: number;
					xp_earned_today: number;
				};
				ComputedFields: never;
				Insert: {
					change_count?: number;
					choice_reminder_dismissed_at?: string | null;
					chosen_at?: string | null;
					constance_days_this_week?: number;
					constance_week_start?: string | null;
					created_at?: string;
					current_streak?: number;
					equipped_skin_id?: string | null;
					last_activity_date?: string | null;
					last_xp_date?: string | null;
					level?: number;
					longest_streak?: number;
					palotin_type: string;
					student_id: string;
					themes_explored?: string[];
					updated_at?: string;
					xp?: number;
					xp_earned_today?: number;
				};
				Update: {
					change_count?: number;
					choice_reminder_dismissed_at?: string | null;
					chosen_at?: string | null;
					constance_days_this_week?: number;
					constance_week_start?: string | null;
					created_at?: string;
					current_streak?: number;
					equipped_skin_id?: string | null;
					last_activity_date?: string | null;
					last_xp_date?: string | null;
					level?: number;
					longest_streak?: number;
					palotin_type?: string;
					student_id?: string;
					themes_explored?: string[];
					updated_at?: string;
					xp?: number;
					xp_earned_today?: number;
				};
				Relationships: [
					{
						foreignKeyName: 'student_buddies_equipped_skin_id_fkey';
						columns: ['equipped_skin_id'];
						isOneToOne: false;
						referencedRelation: 'buddy_skins';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_buddies_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_buddies_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_buddies_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_carnet_opt_outs: {
				Row: {
					stopped_at: string;
					stopped_by: string | null;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					stopped_at?: string;
					stopped_by?: string | null;
					student_id: string;
				};
				Update: {
					stopped_at?: string;
					stopped_by?: string | null;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_carnet_opt_outs_stopped_by_fkey';
						columns: ['stopped_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_carnet_opt_outs_stopped_by_fkey';
						columns: ['stopped_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_carnet_opt_outs_stopped_by_fkey';
						columns: ['stopped_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_carnet_opt_outs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_carnet_opt_outs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_carnet_opt_outs_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_checklist_progress: {
				Row: {
					checklist_item_id: string;
					completed_at: string | null;
					created_at: string;
					id: string;
					is_completed: boolean;
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					checklist_item_id: string;
					completed_at?: string | null;
					created_at?: string;
					id?: string;
					is_completed?: boolean;
					student_id: string;
					updated_at?: string;
				};
				Update: {
					checklist_item_id?: string;
					completed_at?: string | null;
					created_at?: string;
					id?: string;
					is_completed?: boolean;
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_checklist_progress_checklist_item_id_fkey';
						columns: ['checklist_item_id'];
						isOneToOne: false;
						referencedRelation: 'chapter_checklist_items';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_checklist_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_checklist_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_checklist_progress_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_combat_moves: {
				Row: {
					announced_at: string | null;
					earned_at: string;
					move_key: string;
					notion_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					announced_at?: string | null;
					earned_at?: string;
					move_key: string;
					notion_id: string;
					student_id: string;
				};
				Update: {
					announced_at?: string | null;
					earned_at?: string;
					move_key?: string;
					notion_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_combat_moves_notion_id_fkey';
						columns: ['notion_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_combat_moves_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_combat_moves_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_combat_moves_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_competence_level: {
				Row: {
					last_recalc_at: string;
					math_competence_id: string;
					missing_for_next: Json | null;
					niveau: string;
					student_id: string;
					task_count: number | null;
					validated_observables: Json | null;
				};
				ComputedFields: never;
				Insert: {
					last_recalc_at?: string;
					math_competence_id: string;
					missing_for_next?: Json | null;
					niveau: string;
					student_id: string;
					task_count?: number | null;
					validated_observables?: Json | null;
				};
				Update: {
					last_recalc_at?: string;
					math_competence_id?: string;
					missing_for_next?: Json | null;
					niveau?: string;
					student_id?: string;
					task_count?: number | null;
					validated_observables?: Json | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_competence_level_math_competence_id_fkey';
						columns: ['math_competence_id'];
						isOneToOne: false;
						referencedRelation: 'math_competences';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_competence_level_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_competence_level_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_competence_level_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_emails: {
				Row: {
					confirm_attempts: number;
					confirmed_at: string | null;
					created_at: string;
					email: string | null;
					email_sent_at: string | null;
					expires_at: string | null;
					pending_email: string | null;
					pending_taken: boolean;
					student_id: string;
					token_hash: string | null;
				};
				ComputedFields: never;
				Insert: {
					confirm_attempts?: number;
					confirmed_at?: string | null;
					created_at?: string;
					email?: string | null;
					email_sent_at?: string | null;
					expires_at?: string | null;
					pending_email?: string | null;
					pending_taken?: boolean;
					student_id: string;
					token_hash?: string | null;
				};
				Update: {
					confirm_attempts?: number;
					confirmed_at?: string | null;
					created_at?: string;
					email?: string | null;
					email_sent_at?: string | null;
					expires_at?: string | null;
					pending_email?: string | null;
					pending_taken?: boolean;
					student_id?: string;
					token_hash?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_emails_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_emails_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_emails_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_exercise_mastery: {
				Row: {
					exercise_id: string;
					id: string;
					status: string;
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					exercise_id: string;
					id?: string;
					status?: string;
					student_id: string;
					updated_at?: string;
				};
				Update: {
					exercise_id?: string;
					id?: string;
					status?: string;
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_exercise_mastery_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'student_exercise_mastery_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_exercise_mastery_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_last_visits: {
				Row: {
					last_visit_date: string;
					student_id: string;
					week_celebrated_on: string | null;
					welcome_back_on: string | null;
				};
				ComputedFields: never;
				Insert: {
					last_visit_date: string;
					student_id: string;
					week_celebrated_on?: string | null;
					welcome_back_on?: string | null;
				};
				Update: {
					last_visit_date?: string;
					student_id?: string;
					week_celebrated_on?: string | null;
					welcome_back_on?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_last_visits_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_last_visits_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_last_visits_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_mathou_decorations: {
				Row: {
					decoration: string;
					price_paid: number;
					purchased_at: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					decoration: string;
					price_paid: number;
					purchased_at?: string;
					student_id: string;
				};
				Update: {
					decoration?: string;
					price_paid?: number;
					purchased_at?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_mathou_decorations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_mathou_decorations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_mathou_decorations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_mathoux: {
				Row: {
					asleep: boolean;
					best_stage: string;
					collar: string | null;
					decoration: string | null;
					first_seen_at: string;
					glasses: string | null;
					hat: string | null;
					notion_id: string;
					rewarded_grades: string[];
					rewarded_stage: string | null;
					starred_grades: string[];
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					asleep?: boolean;
					best_stage: string;
					collar?: string | null;
					decoration?: string | null;
					first_seen_at?: string;
					glasses?: string | null;
					hat?: string | null;
					notion_id: string;
					rewarded_grades?: string[];
					rewarded_stage?: string | null;
					starred_grades?: string[];
					student_id: string;
					updated_at?: string;
				};
				Update: {
					asleep?: boolean;
					best_stage?: string;
					collar?: string | null;
					decoration?: string | null;
					first_seen_at?: string;
					glasses?: string | null;
					hat?: string | null;
					notion_id?: string;
					rewarded_grades?: string[];
					rewarded_stage?: string | null;
					starred_grades?: string[];
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_mathoux_collar_fkey';
						columns: ['student_id', 'collar'];
						isOneToOne: false;
						referencedRelation: 'student_mathou_decorations';
						referencedColumns: ['student_id', 'decoration'];
					},
					{
						foreignKeyName: 'student_mathoux_decoration_fkey';
						columns: ['student_id', 'decoration'];
						isOneToOne: false;
						referencedRelation: 'student_mathou_decorations';
						referencedColumns: ['student_id', 'decoration'];
					},
					{
						foreignKeyName: 'student_mathoux_glasses_fkey';
						columns: ['student_id', 'glasses'];
						isOneToOne: false;
						referencedRelation: 'student_mathou_decorations';
						referencedColumns: ['student_id', 'decoration'];
					},
					{
						foreignKeyName: 'student_mathoux_hat_fkey';
						columns: ['student_id', 'hat'];
						isOneToOne: false;
						referencedRelation: 'student_mathou_decorations';
						referencedColumns: ['student_id', 'decoration'];
					},
					{
						foreignKeyName: 'student_mathoux_notion_id_fkey';
						columns: ['notion_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_mathoux_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_mathoux_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_mathoux_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_observable_state: {
				Row: {
					count_minus: number;
					count_plus: number;
					is_acquis: boolean;
					last_attempt_at: string | null;
					observable_id: string;
					student_id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					count_minus?: number;
					count_plus?: number;
					is_acquis?: boolean;
					last_attempt_at?: string | null;
					observable_id: string;
					student_id: string;
					updated_at?: string;
				};
				Update: {
					count_minus?: number;
					count_plus?: number;
					is_acquis?: boolean;
					last_attempt_at?: string | null;
					observable_id?: string;
					student_id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_observable_state_observable_id_fkey';
						columns: ['observable_id'];
						isOneToOne: false;
						referencedRelation: 'observables';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_observable_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_observable_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_observable_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_point_state: {
				Row: {
					distinct_template_successes: number;
					is_acquired: boolean;
					last_attempt_at: string | null;
					last_success_at: string | null;
					needs_remediation: boolean;
					point_id: string;
					student_id: string;
					success_days: number;
					total_successes: number;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					distinct_template_successes?: number;
					is_acquired?: boolean;
					last_attempt_at?: string | null;
					last_success_at?: string | null;
					needs_remediation?: boolean;
					point_id: string;
					student_id: string;
					success_days?: number;
					total_successes?: number;
					updated_at?: string;
				};
				Update: {
					distinct_template_successes?: number;
					is_acquired?: boolean;
					last_attempt_at?: string | null;
					last_success_at?: string | null;
					needs_remediation?: boolean;
					point_id?: string;
					student_id?: string;
					success_days?: number;
					total_successes?: number;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_point_state_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_print_settings: {
				Row: {
					easy_reading: boolean;
					student_id: string;
					text_size: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					easy_reading?: boolean;
					student_id: string;
					text_size?: string;
					updated_at?: string;
				};
				Update: {
					easy_reading?: boolean;
					student_id?: string;
					text_size?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_print_settings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_print_settings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_print_settings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_warnings: {
				Row: {
					academic_period_id: string;
					class_id: string;
					created_at: string | null;
					created_by: string;
					deleted_at: string | null;
					deleted_by: string | null;
					deletion_context: Json | null;
					id: string;
					student_id: string;
					updated_at: string | null;
					warning_type: string;
				};
				ComputedFields: never;
				Insert: {
					academic_period_id: string;
					class_id: string;
					created_at?: string | null;
					created_by: string;
					deleted_at?: string | null;
					deleted_by?: string | null;
					deletion_context?: Json | null;
					id?: string;
					student_id: string;
					updated_at?: string | null;
					warning_type: string;
				};
				Update: {
					academic_period_id?: string;
					class_id?: string;
					created_at?: string | null;
					created_by?: string;
					deleted_at?: string | null;
					deleted_by?: string | null;
					deletion_context?: Json | null;
					id?: string;
					student_id?: string;
					updated_at?: string | null;
					warning_type?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'student_warnings_academic_period_id_fkey';
						columns: ['academic_period_id'];
						isOneToOne: false;
						referencedRelation: 'academic_periods';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_deleted_by_fkey';
						columns: ['deleted_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_deleted_by_fkey';
						columns: ['deleted_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_deleted_by_fkey';
						columns: ['deleted_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			tags: {
				Row: {
					created_at: string;
					created_by: string | null;
					id: string;
					name: string;
					slug: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by?: string | null;
					id?: string;
					name: string;
					slug?: never;
				};
				Update: {
					created_at?: string;
					created_by?: string | null;
					id?: string;
					name?: string;
					slug?: never;
				};
				Relationships: [];
			};
			terms_acceptances: {
				Row: {
					accepted_at: string;
					id: string;
					terms_version: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					accepted_at?: string;
					id?: string;
					terms_version: string;
					user_id: string;
				};
				Update: {
					accepted_at?: string;
					id?: string;
					terms_version?: string;
					user_id?: string;
				};
				Relationships: [];
			};
			test_answers: {
				Row: {
					attempts: number | null;
					created_at: string | null;
					id: string;
					is_correct: boolean | null;
					points: number | null;
					question_instance: NonNullable<Json>;
					status: string | null;
					template_id: string | null;
					test_session_id: string;
					time_spent: number | null;
					user_answer: Json | null;
				};
				ComputedFields: never;
				Insert: {
					attempts?: number | null;
					created_at?: string | null;
					id?: string;
					is_correct?: boolean | null;
					points?: number | null;
					question_instance: NonNullable<Json>;
					status?: string | null;
					template_id?: string | null;
					test_session_id: string;
					time_spent?: number | null;
					user_answer?: Json | null;
				};
				Update: {
					attempts?: number | null;
					created_at?: string | null;
					id?: string;
					is_correct?: boolean | null;
					points?: number | null;
					question_instance?: NonNullable<Json>;
					status?: string | null;
					template_id?: string | null;
					test_session_id?: string;
					time_spent?: number | null;
					user_answer?: Json | null;
				};
				Relationships: [
					{
						foreignKeyName: 'test_answers_test_session_id_fkey';
						columns: ['test_session_id'];
						isOneToOne: false;
						referencedRelation: 'test_sessions';
						referencedColumns: ['id'];
					}
				];
			};
			test_sessions: {
				Row: {
					completed_at: string | null;
					created_at: string | null;
					evaluation_id: string | null;
					grade: number | null;
					id: string;
					items: NonNullable<Json>;
					mode: string;
					points_earned: number | null;
					score: number | null;
					time_limit: number | null;
					time_spent: number | null;
					total_questions: number;
					user_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					completed_at?: string | null;
					created_at?: string | null;
					evaluation_id?: string | null;
					grade?: number | null;
					id?: string;
					items: NonNullable<Json>;
					mode: string;
					points_earned?: number | null;
					score?: number | null;
					time_limit?: number | null;
					time_spent?: number | null;
					total_questions: number;
					user_id?: string | null;
				};
				Update: {
					completed_at?: string | null;
					created_at?: string | null;
					evaluation_id?: string | null;
					grade?: number | null;
					id?: string;
					items?: NonNullable<Json>;
					mode?: string;
					points_earned?: number | null;
					score?: number | null;
					time_limit?: number | null;
					time_spent?: number | null;
					total_questions?: number;
					user_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'test_sessions_evaluation_id_fkey';
						columns: ['evaluation_id'];
						isOneToOne: false;
						referencedRelation: 'evaluations';
						referencedColumns: ['id'];
					}
				];
			};
			tutor_conversations: {
				Row: {
					assignment_id: string | null;
					class_id: string | null;
					created_at: string | null;
					effort_score: number | null;
					ended_at: string | null;
					exercise_correction: string | null;
					exercise_id: string | null;
					exercise_statement: string | null;
					exercise_topic: string | null;
					id: string;
					is_active: boolean | null;
					max_help_level_reached: number | null;
					message_count: number | null;
					started_at: string | null;
					student_id: string;
					topics_covered: string[] | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					assignment_id?: string | null;
					class_id?: string | null;
					created_at?: string | null;
					effort_score?: number | null;
					ended_at?: string | null;
					exercise_correction?: string | null;
					exercise_id?: string | null;
					exercise_statement?: string | null;
					exercise_topic?: string | null;
					id?: string;
					is_active?: boolean | null;
					max_help_level_reached?: number | null;
					message_count?: number | null;
					started_at?: string | null;
					student_id: string;
					topics_covered?: string[] | null;
					updated_at?: string | null;
				};
				Update: {
					assignment_id?: string | null;
					class_id?: string | null;
					created_at?: string | null;
					effort_score?: number | null;
					ended_at?: string | null;
					exercise_correction?: string | null;
					exercise_id?: string | null;
					exercise_statement?: string | null;
					exercise_topic?: string | null;
					id?: string;
					is_active?: boolean | null;
					max_help_level_reached?: number | null;
					message_count?: number | null;
					started_at?: string | null;
					student_id?: string;
					topics_covered?: string[] | null;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'tutor_conversations_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'tutor_conversations_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'tutor_conversations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'tutor_conversations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'tutor_conversations_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			tutor_messages: {
				Row: {
					cheat_detected: boolean | null;
					content: string;
					conversation_id: string;
					created_at: string | null;
					help_level: number | null;
					help_method_used: string | null;
					id: string;
					response_time_ms: number | null;
					role: string;
					tokens_used: number | null;
				};
				ComputedFields: never;
				Insert: {
					cheat_detected?: boolean | null;
					content: string;
					conversation_id: string;
					created_at?: string | null;
					help_level?: number | null;
					help_method_used?: string | null;
					id?: string;
					response_time_ms?: number | null;
					role: string;
					tokens_used?: number | null;
				};
				Update: {
					cheat_detected?: boolean | null;
					content?: string;
					conversation_id?: string;
					created_at?: string | null;
					help_level?: number | null;
					help_method_used?: string | null;
					id?: string;
					response_time_ms?: number | null;
					role?: string;
					tokens_used?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'tutor_messages_conversation_id_fkey';
						columns: ['conversation_id'];
						isOneToOne: false;
						referencedRelation: 'tutor_conversations';
						referencedColumns: ['id'];
					}
				];
			};
			user_folders: {
				Row: {
					color: string | null;
					created_at: string;
					icon: string | null;
					id: string;
					message_count: number | null;
					name: string;
					sort_order: number | null;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					color?: string | null;
					created_at?: string;
					icon?: string | null;
					id?: string;
					message_count?: number | null;
					name: string;
					sort_order?: number | null;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					color?: string | null;
					created_at?: string;
					icon?: string | null;
					id?: string;
					message_count?: number | null;
					name?: string;
					sort_order?: number | null;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'user_folders_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_folders_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_folders_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			user_preferences: {
				Row: {
					created_at: string;
					test_mode_enabled: boolean;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					test_mode_enabled?: boolean;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					test_mode_enabled?: boolean;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [];
			};
			user_presence: {
				Row: {
					last_heartbeat: string;
					status: string;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					last_heartbeat?: string;
					status?: string;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					last_heartbeat?: string;
					status?: string;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'user_presence_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_presence_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_presence_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: true;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			user_restrictions: {
				Row: {
					created_at: string;
					expires_at: string | null;
					id: string;
					reason: string;
					restricted_by: string;
					restriction_type: string;
					scope_id: string | null;
					scope_type: string;
					updated_at: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					expires_at?: string | null;
					id?: string;
					reason: string;
					restricted_by: string;
					restriction_type: string;
					scope_id?: string | null;
					scope_type: string;
					updated_at?: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					expires_at?: string | null;
					id?: string;
					reason?: string;
					restricted_by?: string;
					restriction_type?: string;
					scope_id?: string | null;
					scope_type?: string;
					updated_at?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'user_restrictions_restricted_by_fkey';
						columns: ['restricted_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_restrictions_restricted_by_fkey';
						columns: ['restricted_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_restrictions_restricted_by_fkey';
						columns: ['restricted_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_restrictions_scope_id_fkey';
						columns: ['scope_id'];
						isOneToOne: false;
						referencedRelation: 'conversations';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_restrictions_scope_id_fkey';
						columns: ['scope_id'];
						isOneToOne: false;
						referencedRelation: 'user_conversations_view';
						referencedColumns: ['conversation_id'];
					},
					{
						foreignKeyName: 'user_restrictions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_restrictions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_restrictions_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			user_whiteboard_template_favorites: {
				Row: {
					created_at: string;
					template_id: string;
					user_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					template_id: string;
					user_id: string;
				};
				Update: {
					created_at?: string;
					template_id?: string;
					user_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'user_whiteboard_template_favorites_template_id_fkey';
						columns: ['template_id'];
						isOneToOne: false;
						referencedRelation: 'whiteboard_templates';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_whiteboard_template_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'user_whiteboard_template_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'user_whiteboard_template_favorites_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			vip_card_config: {
				Row: {
					common_probability: number;
					config_name: string;
					created_at: string;
					description: string | null;
					epic_probability: number;
					id: string;
					is_active: boolean;
					legendary_probability: number;
					rare_probability: number;
					updated_at: string;
					valid_from: string | null;
					valid_until: string | null;
				};
				ComputedFields: never;
				Insert: {
					common_probability: number;
					config_name: string;
					created_at?: string;
					description?: string | null;
					epic_probability: number;
					id?: string;
					is_active?: boolean;
					legendary_probability: number;
					rare_probability: number;
					updated_at?: string;
					valid_from?: string | null;
					valid_until?: string | null;
				};
				Update: {
					common_probability?: number;
					config_name?: string;
					created_at?: string;
					description?: string | null;
					epic_probability?: number;
					id?: string;
					is_active?: boolean;
					legendary_probability?: number;
					rare_probability?: number;
					updated_at?: string;
					valid_from?: string | null;
					valid_until?: string | null;
				};
				Relationships: [];
			};
			vip_card_templates: {
				Row: {
					action: Json | null;
					base_price: number;
					category: string | null;
					created_at: string;
					description: string;
					id: string;
					image_path: string;
					is_enabled: boolean;
					is_purchasable: boolean;
					max_owned_per_student: number;
					name: string;
					rarity: string;
					sell_price: number | null;
					sort_order: number | null;
					updated_at: string;
					uses_total: number | null;
				};
				ComputedFields: never;
				Insert: {
					action?: Json | null;
					base_price?: number;
					category?: string | null;
					created_at?: string;
					description: string;
					id: string;
					image_path: string;
					is_enabled?: boolean;
					is_purchasable?: boolean;
					max_owned_per_student?: number;
					name: string;
					rarity: string;
					sell_price?: number | null;
					sort_order?: number | null;
					updated_at?: string;
					uses_total?: number | null;
				};
				Update: {
					action?: Json | null;
					base_price?: number;
					category?: string | null;
					created_at?: string;
					description?: string;
					id?: string;
					image_path?: string;
					is_enabled?: boolean;
					is_purchasable?: boolean;
					max_owned_per_student?: number;
					name?: string;
					rarity?: string;
					sell_price?: number | null;
					sort_order?: number | null;
					updated_at?: string;
					uses_total?: number | null;
				};
				Relationships: [];
			};
			vip_cards_activity: {
				Row: {
					action: string;
					card_instance_id: string;
					card_template_id: string;
					created_at: string;
					id: string;
					metadata: Json | null;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					action: string;
					card_instance_id: string;
					card_template_id: string;
					created_at?: string;
					id?: string;
					metadata?: Json | null;
					student_id: string;
				};
				Update: {
					action?: string;
					card_instance_id?: string;
					card_template_id?: string;
					created_at?: string;
					id?: string;
					metadata?: Json | null;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'vip_cards_activity_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'vip_cards_activity_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'vip_cards_activity_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			web_vital_samples: {
				Row: {
					created_at: string;
					device_type: string;
					id: string;
					metric: string;
					route: string;
					value: number;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					device_type: string;
					id?: string;
					metric: string;
					route: string;
					value: number;
				};
				Update: {
					created_at?: string;
					device_type?: string;
					id?: string;
					metric?: string;
					route?: string;
					value?: number;
				};
				Relationships: [];
			};
			weekly_best_rewards: {
				Row: {
					best_reward_game_id: string | null;
					best_reward_game_type: string;
					best_theoretical_reward: number;
					bonus_awarded: number | null;
					bonus_awarded_at: string | null;
					created_at: string;
					id: string;
					student_id: string;
					updated_at: string;
					week_end: string;
					week_start: string;
				};
				ComputedFields: never;
				Insert: {
					best_reward_game_id?: string | null;
					best_reward_game_type: string;
					best_theoretical_reward?: number;
					bonus_awarded?: number | null;
					bonus_awarded_at?: string | null;
					created_at?: string;
					id?: string;
					student_id: string;
					updated_at?: string;
					week_end: string;
					week_start: string;
				};
				Update: {
					best_reward_game_id?: string | null;
					best_reward_game_type?: string;
					best_theoretical_reward?: number;
					bonus_awarded?: number | null;
					bonus_awarded_at?: string | null;
					created_at?: string;
					id?: string;
					student_id?: string;
					updated_at?: string;
					week_end?: string;
					week_start?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'weekly_best_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'weekly_best_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'weekly_best_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			weekly_rewards: {
				Row: {
					class_id: string;
					created_at: string;
					gidouilles_awarded: number | null;
					id: string;
					reason: string | null;
					student_id: string;
					week_end: string;
					week_start: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					created_at?: string;
					gidouilles_awarded?: number | null;
					id?: string;
					reason?: string | null;
					student_id: string;
					week_end: string;
					week_start: string;
				};
				Update: {
					class_id?: string;
					created_at?: string;
					gidouilles_awarded?: number | null;
					id?: string;
					reason?: string | null;
					student_id?: string;
					week_end?: string;
					week_start?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'weekly_rewards_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'weekly_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'weekly_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'weekly_rewards_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			welcome_emails_sent: {
				Row: {
					id: string;
					sent_at: string;
					sent_by: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					id?: string;
					sent_at?: string;
					sent_by: string;
					student_id: string;
				};
				Update: {
					id?: string;
					sent_at?: string;
					sent_by?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'welcome_emails_sent_sent_by_fkey';
						columns: ['sent_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'welcome_emails_sent_sent_by_fkey';
						columns: ['sent_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'welcome_emails_sent_sent_by_fkey';
						columns: ['sent_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'welcome_emails_sent_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'welcome_emails_sent_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'welcome_emails_sent_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			whiteboard_export_counters: {
				Row: {
					class_id: string;
					counter: number;
					created_at: string;
					export_date: string;
					id: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					class_id: string;
					counter?: number;
					created_at?: string;
					export_date: string;
					id?: string;
					updated_at?: string;
				};
				Update: {
					class_id?: string;
					counter?: number;
					created_at?: string;
					export_date?: string;
					id?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'whiteboard_export_counters_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			whiteboard_templates: {
				Row: {
					category: Database['public']['Enums']['whiteboard_template_category'];
					created_at: string;
					created_by: string | null;
					description: string | null;
					id: string;
					is_public: boolean;
					is_system: boolean;
					name: string;
					page_data: NonNullable<Json>;
					thumbnail: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					category: Database['public']['Enums']['whiteboard_template_category'];
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					id?: string;
					is_public?: boolean;
					is_system?: boolean;
					name: string;
					page_data: NonNullable<Json>;
					thumbnail?: string | null;
					updated_at?: string;
				};
				Update: {
					category?: Database['public']['Enums']['whiteboard_template_category'];
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					id?: string;
					is_public?: boolean;
					is_system?: boolean;
					name?: string;
					page_data?: NonNullable<Json>;
					thumbnail?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'whiteboard_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'whiteboard_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'whiteboard_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			worksheet_assignment_classes: {
				Row: {
					assignment_id: string;
					class_id: string;
					created_at: string;
					id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					class_id: string;
					created_at?: string;
					id?: string;
				};
				Update: {
					assignment_id?: string;
					class_id?: string;
					created_at?: string;
					id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_classes_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_classes_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_assignment_departure_groups: {
				Row: {
					assignment_id: string;
					class_id: string;
					departed_at: string;
					guidance_level: string | null;
					id: string;
					student_id: string;
					worksheet_track_id: string | null;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					class_id: string;
					departed_at?: string;
					guidance_level?: string | null;
					id?: string;
					student_id: string;
					worksheet_track_id?: string | null;
				};
				Update: {
					assignment_id?: string;
					class_id?: string;
					departed_at?: string;
					guidance_level?: string | null;
					id?: string;
					student_id?: string;
					worksheet_track_id?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_departure_groups_worksheet_track_id_fkey';
						columns: ['worksheet_track_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_tracks';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_assignment_exercise_settings: {
				Row: {
					assignment_id: string;
					created_at: string;
					id: string;
					show_correction: boolean;
					updated_at: string;
					worksheet_exercise_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					created_at?: string;
					id?: string;
					show_correction: boolean;
					updated_at?: string;
					worksheet_exercise_id: string;
				};
				Update: {
					assignment_id?: string;
					created_at?: string;
					id?: string;
					show_correction?: boolean;
					updated_at?: string;
					worksheet_exercise_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_exercise_settin_worksheet_exercise_id_fkey';
						columns: ['worksheet_exercise_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_exercise_settings_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_assignment_group_members: {
				Row: {
					assignment_id: string;
					created_at: string;
					group_id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					created_at?: string;
					group_id: string;
					student_id: string;
				};
				Update: {
					assignment_id?: string;
					created_at?: string;
					group_id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_group_members_group';
						columns: ['group_id', 'assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignment_groups';
						referencedColumns: ['id', 'assignment_id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_group_members_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			worksheet_assignment_groups: {
				Row: {
					assignment_id: string;
					created_at: string;
					guidance_level: string;
					id: string;
					name: string;
					position: number;
					updated_at: string;
					worksheet_track_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					created_at?: string;
					guidance_level: string;
					id?: string;
					name: string;
					position?: number;
					updated_at?: string;
					worksheet_track_id: string;
				};
				Update: {
					assignment_id?: string;
					created_at?: string;
					guidance_level?: string;
					id?: string;
					name?: string;
					position?: number;
					updated_at?: string;
					worksheet_track_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_groups_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_groups_worksheet_track_id_fkey';
						columns: ['worksheet_track_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_tracks';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_assignment_history: {
				Row: {
					assignment_id: string;
					id: string;
					valid_from: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					id?: string;
					valid_from?: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				};
				Update: {
					assignment_id?: string;
					id?: string;
					valid_from?: string;
					worksheet_track_id?: string;
					worksheet_version_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_history_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_history_worksheet_track_id_fkey';
						columns: ['worksheet_track_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_tracks';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_history_worksheet_version_id_fkey';
						columns: ['worksheet_version_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_versions';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_assignment_students: {
				Row: {
					assignment_id: string;
					created_at: string;
					id: string;
					student_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					created_at?: string;
					id?: string;
					student_id: string;
				};
				Update: {
					assignment_id?: string;
					created_at?: string;
					id?: string;
					student_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignment_students_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignment_students_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			worksheet_assignments: {
				Row: {
					assigned_at: string;
					available_from: string | null;
					closes_at: string | null;
					correction_release_at: string | null;
					correction_release_mode: string | null;
					created_at: string;
					created_by: string;
					guidance_level: string;
					id: string;
					individualized: boolean | null;
					instructions: string | null;
					show_corrections: boolean | null;
					status: string | null;
					title: string | null;
					updated_at: string;
					worksheet_id: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				};
				ComputedFields: never;
				Insert: {
					assigned_at?: string;
					available_from?: string | null;
					closes_at?: string | null;
					correction_release_at?: string | null;
					correction_release_mode?: string | null;
					created_at?: string;
					created_by: string;
					guidance_level?: string;
					id?: string;
					individualized?: boolean | null;
					instructions?: string | null;
					show_corrections?: boolean | null;
					status?: string | null;
					title?: string | null;
					updated_at?: string;
					worksheet_id: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				};
				Update: {
					assigned_at?: string;
					available_from?: string | null;
					closes_at?: string | null;
					correction_release_at?: string | null;
					correction_release_mode?: string | null;
					created_at?: string;
					created_by?: string;
					guidance_level?: string;
					id?: string;
					individualized?: boolean | null;
					instructions?: string | null;
					show_corrections?: boolean | null;
					status?: string | null;
					title?: string | null;
					updated_at?: string;
					worksheet_id?: string;
					worksheet_track_id?: string;
					worksheet_version_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_assignments_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignments_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_assignments_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_assignments_track_fkey';
						columns: ['worksheet_id', 'worksheet_track_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_tracks';
						referencedColumns: ['worksheet_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_assignments_version_fkey';
						columns: ['worksheet_id', 'worksheet_version_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_versions';
						referencedColumns: ['worksheet_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_assignments_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_classifications: {
				Row: {
					created_at: string;
					node_id: string;
					position: number;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					node_id: string;
					position?: number;
					worksheet_id: string;
				};
				Update: {
					created_at?: string;
					node_id?: string;
					position?: number;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_classifications_node_id_fkey';
						columns: ['node_id'];
						isOneToOne: false;
						referencedRelation: 'classification_nodes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_classifications_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_error_reports: {
				Row: {
					assignment_id: string;
					created_at: string;
					description: string;
					id: string;
					response: string | null;
					reviewed_at: string | null;
					reviewed_by: string | null;
					seed: number | null;
					status: string;
					student_id: string;
					updated_at: string;
					variation_index: number | null;
					worksheet_exercise_id: string;
				};
				ComputedFields: never;
				Insert: {
					assignment_id: string;
					created_at?: string;
					description: string;
					id?: string;
					response?: string | null;
					reviewed_at?: string | null;
					reviewed_by?: string | null;
					seed?: number | null;
					status?: string;
					student_id: string;
					updated_at?: string;
					variation_index?: number | null;
					worksheet_exercise_id: string;
				};
				Update: {
					assignment_id?: string;
					created_at?: string;
					description?: string;
					id?: string;
					response?: string | null;
					reviewed_at?: string | null;
					reviewed_by?: string | null;
					seed?: number | null;
					status?: string;
					student_id?: string;
					updated_at?: string;
					variation_index?: number | null;
					worksheet_exercise_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_error_reports_assignment_id_fkey';
						columns: ['assignment_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_assignments';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_reviewed_by_fkey';
						columns: ['reviewed_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_error_reports_worksheet_exercise_id_fkey';
						columns: ['worksheet_exercise_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_exercises';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_exercise_track_exclusions: {
				Row: {
					created_at: string;
					track_id: string;
					worksheet_exercise_id: string;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					track_id: string;
					worksheet_exercise_id: string;
					worksheet_id: string;
				};
				Update: {
					created_at?: string;
					track_id?: string;
					worksheet_exercise_id?: string;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_exercise_track_exclusions_line_fkey';
						columns: ['worksheet_id', 'worksheet_exercise_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_exercises';
						referencedColumns: ['worksheet_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_exercise_track_exclusions_track_fkey';
						columns: ['worksheet_id', 'track_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_tracks';
						referencedColumns: ['worksheet_id', 'id'];
					}
				];
			};
			worksheet_exercises: {
				Row: {
					answer_frame_lines: Json | null;
					correction_visible: boolean | null;
					created_at: string;
					custom_instructions: string | null;
					exercise_id: string;
					exercise_version_id: string;
					id: string;
					is_essential: boolean;
					line_id: string;
					points: number | null;
					position: number;
					section_id: string | null;
					translations: Json | null;
					updated_at: string;
					variant_config: Json | null;
					variant_mode: string | null;
					variation_index: number | null;
					worksheet_id: string;
					worksheet_version_id: string;
				};
				ComputedFields: never;
				Insert: {
					answer_frame_lines?: Json | null;
					correction_visible?: boolean | null;
					created_at?: string;
					custom_instructions?: string | null;
					exercise_id: string;
					exercise_version_id: string;
					id?: string;
					is_essential?: boolean;
					line_id: string;
					points?: number | null;
					position: number;
					section_id?: string | null;
					translations?: Json | null;
					updated_at?: string;
					variant_config?: Json | null;
					variant_mode?: string | null;
					variation_index?: number | null;
					worksheet_id: string;
					worksheet_version_id: string;
				};
				Update: {
					answer_frame_lines?: Json | null;
					correction_visible?: boolean | null;
					created_at?: string;
					custom_instructions?: string | null;
					exercise_id?: string;
					exercise_version_id?: string;
					id?: string;
					is_essential?: boolean;
					line_id?: string;
					points?: number | null;
					position?: number;
					section_id?: string | null;
					translations?: Json | null;
					updated_at?: string;
					variant_config?: Json | null;
					variant_mode?: string | null;
					variation_index?: number | null;
					worksheet_id?: string;
					worksheet_version_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_exercises_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_levels';
						referencedColumns: ['exercise_id'];
					},
					{
						foreignKeyName: 'worksheet_exercises_exercise_id_fkey';
						columns: ['exercise_id'];
						isOneToOne: false;
						referencedRelation: 'exercises';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_exercises_exercise_version_fkey';
						columns: ['exercise_id', 'exercise_version_id'];
						isOneToOne: false;
						referencedRelation: 'exercise_versions';
						referencedColumns: ['exercise_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_exercises_section_in_version_fkey';
						columns: ['worksheet_version_id', 'section_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_sections';
						referencedColumns: ['worksheet_version_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_exercises_version_fkey';
						columns: ['worksheet_id', 'worksheet_version_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_versions';
						referencedColumns: ['worksheet_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_exercises_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_instances: {
				Row: {
					created_at: string;
					generated_at: string;
					id: string;
					instance_data: NonNullable<Json>;
					status: string | null;
					student_id: string;
					updated_at: string;
					variant_seed: number;
					variant_version: string | null;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					generated_at?: string;
					id?: string;
					instance_data?: NonNullable<Json>;
					status?: string | null;
					student_id: string;
					updated_at?: string;
					variant_seed: number;
					variant_version?: string | null;
					worksheet_id: string;
				};
				Update: {
					created_at?: string;
					generated_at?: string;
					id?: string;
					instance_data?: NonNullable<Json>;
					status?: string | null;
					student_id?: string;
					updated_at?: string;
					variant_seed?: number;
					variant_version?: string | null;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_instances_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_instances_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_instances_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_instances_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_sections: {
				Row: {
					created_at: string;
					id: string;
					instructions: string | null;
					line_id: string;
					points_total: number | null;
					position: number;
					title: string;
					translations: Json | null;
					updated_at: string;
					worksheet_id: string;
					worksheet_version_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					instructions?: string | null;
					line_id: string;
					points_total?: number | null;
					position: number;
					title: string;
					translations?: Json | null;
					updated_at?: string;
					worksheet_id: string;
					worksheet_version_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					instructions?: string | null;
					line_id?: string;
					points_total?: number | null;
					position?: number;
					title?: string;
					translations?: Json | null;
					updated_at?: string;
					worksheet_id?: string;
					worksheet_version_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_sections_version_fkey';
						columns: ['worksheet_id', 'worksheet_version_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_versions';
						referencedColumns: ['worksheet_id', 'id'];
					},
					{
						foreignKeyName: 'worksheet_sections_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_styles: {
				Row: {
					common_typst: string;
					created_at: string;
					description: string | null;
					id: string;
					name: string;
					owner_id: string | null;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					common_typst?: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					name: string;
					owner_id?: string | null;
					updated_at?: string;
				};
				Update: {
					common_typst?: string;
					created_at?: string;
					description?: string | null;
					id?: string;
					name?: string;
					owner_id?: string | null;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_styles_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_styles_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_styles_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			worksheet_templates: {
				Row: {
					created_at: string;
					created_by: string | null;
					description: string | null;
					form: string;
					id: string;
					name: string;
					placeholders: Json | null;
					style_id: string | null;
					template_content: string;
					updated_at: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					form?: string;
					id?: string;
					name: string;
					placeholders?: Json | null;
					style_id?: string | null;
					template_content: string;
					updated_at?: string;
				};
				Update: {
					created_at?: string;
					created_by?: string | null;
					description?: string | null;
					form?: string;
					id?: string;
					name?: string;
					placeholders?: Json | null;
					style_id?: string | null;
					template_content?: string;
					updated_at?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheet_templates_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheet_templates_style_id_fkey';
						columns: ['style_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_styles';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_tracks: {
				Row: {
					created_at: string;
					id: string;
					is_main: boolean;
					name: string | null;
					position: number;
					updated_at: string;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					is_main?: boolean;
					name?: string | null;
					position?: number;
					updated_at?: string;
					worksheet_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					is_main?: boolean;
					name?: string | null;
					position?: number;
					updated_at?: string;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_tracks_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheet_versions: {
				Row: {
					created_at: string;
					id: string;
					note: string | null;
					number: number;
					status: string;
					total_points: number | null;
					updated_at: string;
					worksheet_id: string;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string;
					id?: string;
					note?: string | null;
					number: number;
					status?: string;
					total_points?: number | null;
					updated_at?: string;
					worksheet_id: string;
				};
				Update: {
					created_at?: string;
					id?: string;
					note?: string | null;
					number?: number;
					status?: string;
					total_points?: number | null;
					updated_at?: string;
					worksheet_id?: string;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheet_versions_worksheet_id_fkey';
						columns: ['worksheet_id'];
						isOneToOne: false;
						referencedRelation: 'worksheets';
						referencedColumns: ['id'];
					}
				];
			};
			worksheets: {
				Row: {
					archived_at: string | null;
					category: string | null;
					config: Json | null;
					created_at: string;
					created_by: string;
					custom_title: boolean;
					description: string | null;
					estimated_duration_minutes: number | null;
					grades: string[] | null;
					id: string;
					published_at: string | null;
					school_id: string | null;
					status: string;
					style_id: string | null;
					title: string;
					total_points: number | null;
					translations: Json | null;
					type: string;
					updated_at: string;
					version: number | null;
				};
				ComputedFields: never;
				Insert: {
					archived_at?: string | null;
					category?: string | null;
					config?: Json | null;
					created_at?: string;
					created_by: string;
					custom_title?: boolean;
					description?: string | null;
					estimated_duration_minutes?: number | null;
					grades?: string[] | null;
					id?: string;
					published_at?: string | null;
					school_id?: string | null;
					status?: string;
					style_id?: string | null;
					title: string;
					total_points?: number | null;
					translations?: Json | null;
					type?: string;
					updated_at?: string;
					version?: number | null;
				};
				Update: {
					archived_at?: string | null;
					category?: string | null;
					config?: Json | null;
					created_at?: string;
					created_by?: string;
					custom_title?: boolean;
					description?: string | null;
					estimated_duration_minutes?: number | null;
					grades?: string[] | null;
					id?: string;
					published_at?: string | null;
					school_id?: string | null;
					status?: string;
					style_id?: string | null;
					title?: string;
					total_points?: number | null;
					translations?: Json | null;
					type?: string;
					updated_at?: string;
					version?: number | null;
				};
				Relationships: [
					{
						foreignKeyName: 'worksheets_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheets_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheets_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'worksheets_school_id_fkey';
						columns: ['school_id'];
						isOneToOne: false;
						referencedRelation: 'schools';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'worksheets_style_id_fkey';
						columns: ['style_id'];
						isOneToOne: false;
						referencedRelation: 'worksheet_styles';
						referencedColumns: ['id'];
					}
				];
			};
		};
		Views: {
			active_student_warnings: {
				Row: {
					academic_period_id: string | null;
					class_id: string | null;
					created_at: string | null;
					created_by: string | null;
					id: string | null;
					student_id: string | null;
					updated_at: string | null;
					warning_type: string | null;
				};
				ComputedFields: never;
				Insert: {
					academic_period_id?: string | null;
					class_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					id?: string | null;
					student_id?: string | null;
					updated_at?: string | null;
					warning_type?: string | null;
				};
				Update: {
					academic_period_id?: string | null;
					class_id?: string | null;
					created_at?: string | null;
					created_by?: string | null;
					id?: string | null;
					student_id?: string | null;
					updated_at?: string | null;
					warning_type?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_warnings_academic_period_id_fkey';
						columns: ['academic_period_id'];
						isOneToOne: false;
						referencedRelation: 'academic_periods';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_warnings_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			admin_content_stats: {
				Row: {
					assignments_24h: number | null;
					completions_24h: number | null;
					total_assessments: number | null;
					total_exercises: number | null;
					total_riddles: number | null;
					total_srs_decks: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			admin_error_stats_24h: {
				Row: {
					critical_errors_1h: number | null;
					critical_errors_24h: number | null;
					error_level_24h: number | null;
					total_errors_1h: number | null;
					total_errors_24h: number | null;
					unresolved_errors: number | null;
					warning_level_24h: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			admin_job_failures: {
				Row: {
					error_messages: string[] | null;
					failure_count: number | null;
					job_name: string | null;
					last_failure: string | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			admin_job_status: {
				Row: {
					completed_at: string | null;
					error_message: string | null;
					execution_time_ms: number | null;
					job_name: string | null;
					metadata: Json | null;
					started_at: string | null;
					status: string | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			admin_online_users: {
				Row: {
					online_users: number | null;
					online_users_1m: number | null;
					online_users_5m: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			admin_pg_cron_jobs: {
				Row: {
					active: boolean | null;
					command: string | null;
					database: string | null;
					jobid: number | null;
					last_run: Json | null;
					nodename: string | null;
					nodeport: number | null;
					schedule: string | null;
					username: string | null;
				};
				ComputedFields: never;
				Insert: {
					active?: boolean | null;
					command?: string | null;
					database?: string | null;
					jobid?: number | null;
					last_run?: never;
					nodename?: string | null;
					nodeport?: number | null;
					schedule?: string | null;
					username?: string | null;
				};
				Update: {
					active?: boolean | null;
					command?: string | null;
					database?: string | null;
					jobid?: number | null;
					last_run?: never;
					nodename?: string | null;
					nodeport?: number | null;
					schedule?: string | null;
					username?: string | null;
				};
				Relationships: [];
			};
			admin_user_activity: {
				Row: {
					active_users_7d: number | null;
					new_users_24h: number | null;
					new_users_30d: number | null;
					new_users_7d: number | null;
					total_admins: number | null;
					total_students: number | null;
					total_teachers: number | null;
					total_users: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			deck_stats_view: {
				Row: {
					config: Json | null;
					created_at: string | null;
					deck_id: string | null;
					deck_type: string | null;
					description: string | null;
					due_count: number | null;
					is_assigned: boolean | null;
					learning_count: number | null;
					name: string | null;
					new_count: number | null;
					owner_id: string | null;
					review_count: number | null;
					total_cards: number | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'srs_decks_owner_id_fkey';
						columns: ['owner_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			exercise_levels: {
				Row: {
					basis: string | null;
					computed_grades: string[] | null;
					exercise_id: string | null;
					extra_grades: string[] | null;
					off_programme: boolean | null;
					unlinked_node_ids: string[] | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			game_scores_unified: {
				Row: {
					game: string | null;
					score: number | null;
					updated_at: string | null;
					user_id: string | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			minesweeper_achievements_compat: {
				Row: {
					created_at: string | null;
					description: string | null;
					difficulty_specific: boolean | null;
					icon: string | null;
					id: string | null;
					name: string | null;
					unlock_condition: string | null;
				};
				ComputedFields: never;
				Insert: {
					created_at?: string | null;
					description?: string | null;
					difficulty_specific?: never;
					icon?: string | null;
					id?: never;
					name?: string | null;
					unlock_condition?: never;
				};
				Update: {
					created_at?: string | null;
					description?: string | null;
					difficulty_specific?: never;
					icon?: string | null;
					id?: never;
					name?: string | null;
					unlock_condition?: never;
				};
				Relationships: [];
			};
			minesweeper_leaderboard: {
				Row: {
					avg_top_10: number | null;
					firstname: string | null;
					games_played: number | null;
					games_won: number | null;
					lastname: string | null;
					rank: number | null;
					role: Database['public']['Enums']['user_role'] | null;
					student_id: string | null;
					top_games_count: number | null;
					total_gidouilles: number | null;
					total_points: number | null;
					win_rate: number | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			minesweeper_multiplayer_leaderboard: {
				Row: {
					avatar_url: string | null;
					firstname: string | null;
					lastname: string | null;
					leaderboard_rank: number | null;
					rank: number | null;
					ranked_best_streak: number | null;
					ranked_losses: number | null;
					ranked_win_streak: number | null;
					ranked_wins: number | null;
					season: string | null;
					student_id: string | null;
					total_gidouilles_earned: number | null;
					total_ranked_matches: number | null;
					win_rate: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			minesweeper_student_achievement_progress: {
				Row: {
					achievement_id: string | null;
					description: string | null;
					difficulty: string | null;
					difficulty_specific: boolean | null;
					game_id: string | null;
					icon: string | null;
					is_unlocked: boolean | null;
					name: string | null;
					student_id: string | null;
					unlocked_at: string | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'minesweeper_student_achievements_game_id_fkey';
						columns: ['game_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_games';
						referencedColumns: ['id'];
					}
				];
			};
			minesweeper_student_achievements_compat: {
				Row: {
					achievement_id: string | null;
					difficulty: string | null;
					game_id: string | null;
					id: string | null;
					student_id: string | null;
					unlocked_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					achievement_id?: never;
					difficulty?: never;
					game_id?: never;
					id?: string | null;
					student_id?: string | null;
					unlocked_at?: string | null;
				};
				Update: {
					achievement_id?: never;
					difficulty?: never;
					game_id?: never;
					id?: string | null;
					student_id?: string | null;
					unlocked_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			minesweeper_tournament_standings: {
				Row: {
					average_3bvs: number | null;
					average_score: number | null;
					firstname: string | null;
					games_won: number | null;
					lastname: string | null;
					position: number | null;
					student_id: string | null;
					tournament_id: string | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'minesweeper_tournament_games_tournament_id_fkey';
						columns: ['tournament_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_tournaments';
						referencedColumns: ['id'];
					}
				];
			};
			resources: {
				Row: {
					grades: string[] | null;
					id: string | null;
					is_public: boolean | null;
					kind: string | null;
					owner_id: string | null;
					slug: string | null;
					status: string | null;
					subtitle: string | null;
					title: string | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			riddle_progress: {
				Row: {
					avatar_url: string | null;
					firstname: string | null;
					last_success_at: string | null;
					lastname: string | null;
					rank: number | null;
					riddles_completed: number | null;
					riddles_gidouilles: number | null;
					student_id: string | null;
					total_attempts: number | null;
				};
				ComputedFields: never;
				Relationships: [];
			};
			riddle_stats: {
				Row: {
					avg_attempts_to_success: number | null;
					created_by: string | null;
					difficulty: number | null;
					first_attempts: number | null;
					genre: string | null;
					pending_validations: number | null;
					riddle_id: string | null;
					riddle_number: number | null;
					second_attempts: number | null;
					success_rate_percent: number | null;
					successful_attempts: number | null;
					third_plus_attempts: number | null;
					title: string | null;
					total_attempts: number | null;
					total_gidouilles_awarded: number | null;
					unique_students: number | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddles_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			riddle_student_history: {
				Row: {
					difficulty: number | null;
					ever_succeeded: boolean | null;
					first_attempt_number: number | null;
					first_success_at: string | null;
					genre: string | null;
					last_attempt_at: string | null;
					latest_attempt_number: number | null;
					max_gidouilles_earned: number | null;
					riddle_id: string | null;
					riddle_number: number | null;
					riddle_title: string | null;
					student_id: string | null;
					total_attempts: number | null;
					total_gidouilles_earned: number | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'riddle_attempts_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_stats';
						referencedColumns: ['riddle_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_riddle_id_fkey';
						columns: ['riddle_id'];
						isOneToOne: false;
						referencedRelation: 'riddles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'riddle_attempts_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_achievement_stats: {
				Row: {
					achievement_count: number | null;
					first_unlock: string | null;
					last_unlock: string | null;
					student_id: string | null;
					total_gidouilles: number | null;
					total_points: number | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_achievements_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			student_coursework_view: {
				Row: {
					category_color: string | null;
					category_icon: string | null;
					category_id: string | null;
					category_name: string | null;
					class_id: string | null;
					class_name: string | null;
					coursework_id: string | null;
					coursework_type: string | null;
					created_time: string | null;
					description: string | null;
					display_order: number | null;
					due_date: string | null;
					due_time: string | null;
					google_course_name: string | null;
					google_course_section: string | null;
					has_student_restrictions: boolean | null;
					max_points: number | null;
					shared_coursework_id: string | null;
					state: string | null;
					title: string | null;
					updated_time: string | null;
					visible: boolean | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'shared_coursework_category_id_fkey';
						columns: ['category_id'];
						isOneToOne: false;
						referencedRelation: 'coursework_categories';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'shared_coursework_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					}
				];
			};
			student_point_state_v: {
				Row: {
					distinct_template_successes: number | null;
					is_acquired: boolean | null;
					last_attempt_at: string | null;
					last_success_at: string | null;
					needs_remediation: boolean | null;
					point_id: string | null;
					student_id: string | null;
					total_successes: number | null;
					updated_at: string | null;
				};
				ComputedFields: never;
				Insert: {
					distinct_template_successes?: number | null;
					is_acquired?: boolean | null;
					last_attempt_at?: string | null;
					last_success_at?: string | null;
					needs_remediation?: boolean | null;
					point_id?: string | null;
					student_id?: string | null;
					total_successes?: number | null;
					updated_at?: string | null;
				};
				Update: {
					distinct_template_successes?: number | null;
					is_acquired?: boolean | null;
					last_attempt_at?: string | null;
					last_success_at?: string | null;
					needs_remediation?: boolean | null;
					point_id?: string | null;
					student_id?: string | null;
					total_successes?: number | null;
					updated_at?: string | null;
				};
				Relationships: [
					{
						foreignKeyName: 'student_point_state_point_id_fkey';
						columns: ['point_id'];
						isOneToOne: false;
						referencedRelation: 'curriculum_points';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'student_point_state_student_id_fkey';
						columns: ['student_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
			user_conversations_view: {
				Row: {
					class_id: string | null;
					conversation_id: string | null;
					created_by: string | null;
					is_archived: boolean | null;
					is_group: boolean | null;
					is_muted: boolean | null;
					last_message_at: string | null;
					last_message_preview: string | null;
					last_read_at: string | null;
					name: string | null;
					other_user_avatar_url: string | null;
					other_user_firstname: string | null;
					other_user_id: string | null;
					other_user_lastname: string | null;
					participant_count: number | null;
					unread_count: number | null;
					updated_at: string | null;
					user_id: string | null;
				};
				ComputedFields: never;
				Relationships: [
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversation_participants_user_id_fkey';
						columns: ['user_id'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'conversations_class_id_fkey';
						columns: ['class_id'];
						isOneToOne: false;
						referencedRelation: 'classes';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'minesweeper_student_achievement_progress';
						referencedColumns: ['student_id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'profiles';
						referencedColumns: ['id'];
					},
					{
						foreignKeyName: 'conversations_created_by_fkey';
						columns: ['created_by'];
						isOneToOne: false;
						referencedRelation: 'riddle_progress';
						referencedColumns: ['student_id'];
					}
				];
			};
		};
		Functions: {
			abandon_multiplayer_match: { Args: { p_match_id: string; p_reason?: string }; Returns: Json };
			abandon_tournament_game: { Args: { p_game_id: string }; Returns: boolean };
			accept_proposal_atomic: { Args: { p_proposal_id: string; p_user_id: string }; Returns: Json };
			account_deletion_files_pending: {
				Args: { p_cleanup_result: Json; p_storage_removed_at: string };
				Returns: boolean;
			};
			active_student_ids: {
				Args: Record<PropertyKey, never>;
				Returns: {
					student_id: string;
				}[];
			};
			add_buddy_xp: {
				Args: { p_is_milestone?: boolean; p_student_id: string; p_xp: number };
				Returns: Json;
			};
			add_busy_calendar: { Args: { p_name: string; p_url: string }; Returns: undefined };
			add_class_holidays: {
				Args: { p_academy: string; p_class_id: string; p_holidays: Json };
				Returns: number;
			};
			add_student_gidouilles: { Args: { p_amount: number; p_student_id: string }; Returns: number };
			add_warning: {
				Args: {
					p_academic_period_id: string;
					p_class_id: string;
					p_student_id: string;
					p_warning_type: string;
				};
				Returns: Json;
			};
			add_warnings_bulk: {
				Args: {
					p_academic_period_id: string;
					p_class_id: string;
					p_student_id: string;
					p_warning_types: string[];
				};
				Returns: Json;
			};
			admin_compose_class: {
				Args: { p_class_id: string; p_student_ids: string[] };
				Returns: {
					enrolled: number;
					moved: number;
				}[];
			};
			app_is_anti_fraud_enabled: { Args: Record<PropertyKey, never>; Returns: boolean };
			apply_private_lesson_transfer: {
				Args: {
					p_ip?: unknown;
					p_token: string;
					p_use_target_class: boolean;
					p_user_agent?: string;
				};
				Returns: Json;
			};
			approve_vip_card: { Args: { p_instance_id: string; p_student_id: string }; Returns: Json };
			are_classmates: { Args: { p_user_id: string }; Returns: boolean };
			assert_can_read_student: { Args: { p_student_id: string }; Returns: undefined };
			assert_teacher_or_admin: { Args: Record<PropertyKey, never>; Returns: undefined };
			assessment_release_at: { Args: { p_worksheet_id: string }; Returns: string };
			auto_accept_exact_proposal: { Args: { p_proposal_id: string }; Returns: Json };
			auto_activate_scheduled_tournaments: { Args: Record<PropertyKey, never>; Returns: number };
			auto_complete_ended_tournaments: { Args: Record<PropertyKey, never>; Returns: number };
			auto_expire_listings: { Args: Record<PropertyKey, never>; Returns: number };
			award_achievement_manual: {
				Args: { p_achievement_id: string; p_reason?: string; p_student_id: string };
				Returns: boolean;
			};
			award_random_vip_card: { Args: { p_student_id: string }; Returns: Json };
			award_vip_card_no_cost:
				| { Args: { p_card_id?: string; p_student_id: string }; Returns: string }
				| {
						Args: {
							p_card_id?: string;
							p_extra_metadata?: Json;
							p_source?: string;
							p_student_id: string;
						};
						Returns: string;
				  };
			award_vip_cards_with_filters: {
				Args: { p_count: number; p_filters?: Json; p_student_id: string };
				Returns: Json;
			};
			award_weekly_best_bonuses: {
				Args: { p_week_end: string; p_week_start: string };
				Returns: number;
			};
			backfill_tournament_scores: {
				Args: { p_tournament_id: string };
				Returns: {
					updated_count: number;
				}[];
			};
			blockly_exercise_attempt_totals: {
				Args: { p_exercise_id: string };
				Returns: {
					any_correct: boolean;
					attempts: number;
					last_attempt_at: string;
					student_id: string;
				}[];
			};
			buy_avatar: { Args: { p_avatar: string; p_student_id: string }; Returns: Json };
			buy_mathou_decoration: {
				Args: { p_decoration: string; p_notion_id: string; p_student_id: string };
				Returns: Json;
			};
			calculate_3bv: { Args: { p_grid_state: Json }; Returns: number };
			calculate_elo_change: {
				Args: { p_loser_elo: number; p_winner_elo: number };
				Returns: number;
			};
			calculate_minesweeper_gidouilles:
				| {
						Args: {
							p_difficulty: string;
							p_hints_used?: number;
							p_student_id: string;
							p_time_seconds: number;
						};
						Returns: number;
				  }
				| {
						Args: {
							p_difficulty: string;
							p_hints_used?: number;
							p_reduced_penalty_hints?: number;
							p_student_id: string;
							p_time_seconds: number;
						};
						Returns: number;
				  };
			calculate_minesweeper_points: {
				Args: {
					p_difficulty: string;
					p_hints_used: number;
					p_student_id: string;
					p_time_seconds: number;
				};
				Returns: number;
			};
			calculate_riddle_gidouilles: {
				Args: { p_attempt_number: number; p_difficulty: number };
				Returns: number;
			};
			calculate_tournament_score: {
				Args: { p_cycle: string; p_difficulty: string; p_grid_3bv: number; p_time_seconds: number };
				Returns: number;
			};
			calculate_week_boundaries: {
				Args: { p_date: string; p_first_day: number };
				Returns: {
					week_end: string;
					week_start: string;
				}[];
			};
			calculate_worksheet_total_points: { Args: { p_worksheet_id: string }; Returns: number };
			can_access_assignment: { Args: { p_assignment_id: string }; Returns: boolean };
			can_access_kanban_board: { Args: { p_board_id: string }; Returns: boolean };
			can_access_kanban_column: { Args: { p_column_id: string }; Returns: boolean };
			can_assign_kanban_card: { Args: { p_assignee: string; p_card_id: string }; Returns: boolean };
			can_grant_kanban_card_assignment: {
				Args: { p_assignee: string; p_card_id: string };
				Returns: boolean;
			};
			can_manage_kanban_card_tag: {
				Args: { p_card_id: string; p_tag_id: string };
				Returns: boolean;
			};
			can_moderate_message: {
				Args: { message_uuid: string; moderator_uuid: string };
				Returns: boolean;
			};
			can_participate_in_tournament: {
				Args: { p_student_id: string; p_tournament_id: string };
				Returns: boolean;
			};
			can_read_assignment: { Args: { p_assignment_id: string }; Returns: boolean };
			can_view_student_profile: { Args: { student_profile_id: string }; Returns: boolean };
			cancel_class_lesson: {
				Args: { p_following?: boolean; p_lesson_id: string };
				Returns: number;
			};
			carnet_contact_by_token: { Args: { p_token: string }; Returns: string };
			carnet_current_exceptions: {
				Args: Record<PropertyKey, never>;
				Returns: {
					evaluation_id: string;
					reason: string;
					student_id: string;
				}[];
			};
			carnet_erase_old_notifications: { Args: Record<PropertyKey, never>; Returns: number };
			carnet_erase_orphan_contacts: { Args: Record<PropertyKey, never>; Returns: number };
			carnet_exception_plan: {
				Args: Record<PropertyKey, never>;
				Returns: {
					contact_id: string;
					email: string;
					episode_ids: string[];
					firstname: string;
					inactivity_days: number;
					overdue_days: number;
					reasons: string[];
					student_id: string;
				}[];
			};
			carnet_is_holiday: { Args: { p_day: string; p_year_id: string }; Returns: boolean };
			carnet_payload: { Args: { p_student_id: string }; Returns: Json };
			carnet_quarterly_plan: {
				Args: Record<PropertyKey, never>;
				Returns: {
					contact_id: string;
					email: string;
					firstname: string;
					period_id: string;
					regular: boolean;
					reviews_up_to_date: boolean;
					student_id: string;
				}[];
			};
			carnet_school_year: { Args: { p_student_id: string }; Returns: Record<string, unknown> };
			carnet_student_is_shared: { Args: { p_student_id: string }; Returns: boolean };
			carnet_sync_exception_episodes: { Args: Record<PropertyKey, never>; Returns: undefined };
			check_achievement_prerequisites: {
				Args: { p_achievement_id: string; p_student_id: string };
				Returns: boolean;
			};
			check_and_increment_rate_limit: {
				Args: { p_key: string; p_max_count: number; p_window_seconds: number };
				Returns: {
					allowed: boolean;
					current_count: number;
					expires_at: string;
				}[];
			};
			check_and_unlock_achievements: { Args: { p_game_id: string }; Returns: Json };
			check_daily_trade_limit: { Args: { p_user_id: string }; Returns: Json };
			check_expired_items: { Args: Record<PropertyKey, never>; Returns: undefined };
			check_gidouilles_balance: {
				Args: { p_required_amount: number; p_user_id: string };
				Returns: Json;
			};
			check_marketplace_enabled: { Args: { p_student_id: string }; Returns: boolean };
			check_match_status: { Args: Record<PropertyKey, never>; Returns: Json };
			check_profanity_simple: { Args: { p_text: string }; Returns: boolean };
			cited_worksheet_ids: { Args: { p_content: string }; Returns: string[] };
			class_regularity_weeks: {
				Args: { p_class_id: string; p_first_day: string; p_min_traces: number };
				Returns: {
					active_days: number;
					student_id: string;
					week_start: string;
				}[];
			};
			class_template_success: {
				Args: { p_class_id: string; p_first_day: string };
				Returns: {
					declared_done: number;
					proved_done: number;
					proved_succeeded: number;
					student_id: string;
					template_id: string;
				}[];
			};
			cleanup_abandoned_minesweeper_games: { Args: Record<PropertyKey, never>; Returns: number };
			cleanup_account_deletion_audit: { Args: Record<PropertyKey, never>; Returns: number };
			cleanup_expired_cache: {
				Args: Record<PropertyKey, never>;
				Returns: {
					deleted_count: number;
				}[];
			};
			cleanup_expired_rate_limits: { Args: Record<PropertyKey, never>; Returns: undefined };
			cleanup_old_audit_logs: { Args: { retention_days?: number }; Returns: number };
			cleanup_old_errors: { Args: { p_days_old?: number }; Returns: number };
			cleanup_old_job_runs: {
				Args: Record<PropertyKey, never>;
				Returns: {
					deleted_count: number;
				}[];
			};
			cleanup_stale_presence: { Args: Record<PropertyKey, never>; Returns: undefined };
			cleanup_stale_queue_entries: { Args: Record<PropertyKey, never>; Returns: undefined };
			cleanup_stale_trades: { Args: Record<PropertyKey, never>; Returns: undefined };
			cleanup_stuck_job_runs: { Args: Record<PropertyKey, never>; Returns: undefined };
			close_school_year: { Args: { p_school_year_id: string }; Returns: Json };
			complete_job_run: {
				Args: { p_error_message?: string; p_metadata?: Json; p_run_id: string; p_status: string };
				Returns: undefined;
			};
			complete_minesweeper_game: {
				Args: { p_game_id: string; p_grid_state: Json };
				Returns: {
					achievements: Json;
					breakdown: Json;
					gidouilles_earned: number;
					points_earned: number;
				}[];
			};
			complete_multiplayer_match: {
				Args: { p_grid_state: Json; p_match_id: string; p_time_seconds: number };
				Returns: Json;
			};
			complete_tournament_game: {
				Args: { p_game_id: string; p_grid_state: Json; p_status: string; p_time_seconds: number };
				Returns: {
					actual_3bvs: number;
					final_status: string;
					grid_3bv: number;
					score: number;
					success: boolean;
				}[];
			};
			comptes_school_leaderboard: {
				Args: { p_limit?: number };
				Returns: {
					firstname: string;
					is_me: boolean;
					rank: number;
					wins: number;
				}[];
			};
			compute_calculer_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_chercher_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_communiquer_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_competence_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_daily_summary: {
				Args: { p_class_id: string; p_student_id: string; p_summary_date: string };
				Returns: string;
			};
			compute_modeliser_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_raisonner_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			compute_representer_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: {
					missing_for_next: Json;
					niveau: string;
					validated_observables: Json;
				}[];
			};
			confirm_parent_contact: { Args: { p_token: string }; Returns: Json };
			count_student_active_cards: {
				Args: { p_card_id: string; p_lock_row?: boolean; p_student_id: string };
				Returns: number;
			};
			count_user_notebooks: { Args: { p_user_id: string }; Returns: number };
			count_user_python_files: { Args: { p_user_id: string }; Returns: number };
			create_1on1_chat: { Args: { p_user1_id: string; p_user2_id: string }; Returns: string };
			create_exercise_version: {
				Args: { p_exercise_id: string; p_note?: string };
				Returns: {
					created_at: string;
					created_by: string;
					exercise_id: string;
					generic_functions: string[] | null;
					id: string;
					note: string | null;
					number: number;
					shared: Json | null;
					updated_at: string;
					variations: Json | null;
				};
				SetofOptions: {
					from: '*';
					to: 'exercise_versions';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			create_short_link: { Args: { p_target: string }; Returns: string };
			create_tournament: {
				Args: {
					p_class_ids?: string[];
					p_description?: string;
					p_difficulty: string;
					p_end_date: string;
					p_name: string;
					p_podium_places?: number;
					p_podium_rewards?: Json;
					p_start_date: string;
					p_top_x_games?: number;
				};
				Returns: string;
			};
			create_worksheet_version: {
				Args: { p_note?: string; p_worksheet_id: string };
				Returns: {
					created_at: string;
					id: string;
					note: string | null;
					number: number;
					status: string;
					total_points: number | null;
					updated_at: string;
					worksheet_id: string;
				};
				SetofOptions: {
					from: '*';
					to: 'worksheet_versions';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			credit_daily_game_reward: {
				Args: {
					p_game_id: string;
					p_game_type: string;
					p_played_at?: string;
					p_school_id: string;
					p_student_id: string;
					p_theoretical_reward: number;
				};
				Returns: {
					actual_reward: number;
					is_first_win: boolean;
					week_best_reward: number;
				}[];
			};
			current_school_year: {
				Args: { p_school_id: string };
				Returns: {
					created_at: string | null;
					end_date: string;
					id: string;
					is_active: boolean | null;
					metadata: Json | null;
					name: string;
					purge_after: string | null;
					school_id: string;
					start_date: string;
					updated_at: string | null;
				}[];
				SetofOptions: {
					from: '*';
					to: 'school_years';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			curriculum_point_reference_counts: { Args: { p_point_id: string }; Returns: Json };
			czar_answer: {
				Args: { p_battle_id: string; p_correct: boolean; p_position: number; p_student_id: string };
				Returns: Json;
			};
			czar_flag: {
				Args: {
					p_battle_id: string;
					p_context: Json;
					p_description: string;
					p_position: number;
					p_student_id: string;
					p_title: string;
				};
				Returns: Json;
			};
			czar_join: { Args: { p_battle_id: string; p_student_id: string }; Returns: Json };
			czar_lock_settled: {
				Args: { p_battle_id: string };
				Returns: {
					class_id: string;
					created_at: string;
					duration_seconds: number;
					ends_at: string | null;
					finished_at: string | null;
					hits_per_student: number;
					hp: number | null;
					id: string;
					join_code: string;
					max_hp: number | null;
					outcome: string | null;
					question_count: number;
					series_id: string | null;
					started_at: string | null;
					status: string;
					teacher_id: string;
					title: string;
					wait_seconds: number;
				};
				SetofOptions: {
					from: '*';
					to: 'czar_battles';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			czar_settle: { Args: { p_battle_id: string }; Returns: Json };
			czar_start: { Args: { p_battle_id: string; p_teacher_id: string }; Returns: Json };
			czar_stop: { Args: { p_battle_id: string; p_teacher_id: string }; Returns: Json };
			delete_all_resolved_errors: { Args: Record<PropertyKey, never>; Returns: number };
			delete_attachment: { Args: { p_attachment_id: string }; Returns: string };
			delete_journal_entry_if_empty: { Args: { p_entry_id: string }; Returns: boolean };
			delete_user_account: { Args: { p_user_id: string }; Returns: Json };
			dictionary_slugify: { Args: { source: string }; Returns: string };
			discard_vip_cards: {
				Args: { p_instance_ids: string[]; p_metadata?: Json; p_student_id: string };
				Returns: Json;
			};
			draw_multiple_vip_cards: {
				Args: {
					p_count: number;
					p_exclude_card_ids?: string[];
					p_force_rarity?: string;
					p_gidouilles_cost?: number;
					p_min_rarity?: string;
					p_only_cards_with_actions?: boolean;
					p_payment_method: string;
					p_student_id: string;
					p_vip_card_instance_id?: string;
				};
				Returns: Json;
			};
			ensure_player_stats_exist: { Args: { p_student_id: string }; Returns: undefined };
			epures_school_leaderboard: {
				Args: { p_limit?: number };
				Returns: {
					firstname: string;
					is_me: boolean;
					rank: number;
					wins: number;
				}[];
			};
			exam_paper_label: {
				Args: {
					paper: Omit<
						Database['public']['Tables']['exam_papers']['Row'],
						Database['public']['Tables']['exam_papers']['ComputedFields']
					>;
				};
				Returns: string;
			};
			execute_trade: { Args: { p_trade_id: string }; Returns: Json };
			exercise_has_valid_share_token: { Args: { exercise_uuid: string }; Returns: boolean };
			exercises_search_vector: {
				Args: { solution_md: string; statement_md: string; tags: string[]; title: string };
				Returns: unknown;
			};
			extract_plain_text_from_tiptap: { Args: { p_content: Json }; Returns: string };
			finalize_tournament: {
				Args: { p_tournament_id: string };
				Returns: {
					reference_updates: number;
					rewards_distributed: number;
					success: boolean;
				}[];
			};
			game_leaderboard: {
				Args: { p_game: string; p_limit?: number; p_scope: string };
				Returns: {
					avatar_url: string;
					firstname: string;
					is_me: boolean;
					is_teacher: boolean;
					rank: number;
					score: number;
					user_id: string;
				}[];
			};
			generate_error_signature: {
				Args: {
					p_error_type: string;
					p_file_path: string;
					p_line_number: number;
					p_message: string;
				};
				Returns: string;
			};
			generate_join_code: { Args: Record<PropertyKey, never>; Returns: string };
			generate_reward_event_description:
				| {
						Args: {
							p_amount: number;
							p_event_type: Database['public']['Enums']['reward_event_type'];
							p_item_name: string;
							p_metadata: Json;
							p_reward_type: Database['public']['Enums']['reward_type'];
						};
						Returns: string;
				  }
				| { Args: { p_delta?: number; p_reason: string; p_source_table: string }; Returns: string };
			generate_share_token: { Args: Record<PropertyKey, never>; Returns: string };
			generate_variant_seed: {
				Args: { p_base_seed?: number; p_student_id: string; p_worksheet_id: string };
				Returns: number;
			};
			get_accessible_kanban_boards: {
				Args: { p_cursor?: string; p_limit?: number };
				Returns: {
					card_count: number;
					class_id: string;
					column_count: number;
					created_at: string;
					id: string;
					owner_id: string;
					title: string;
					updated_at: string;
				}[];
			};
			get_achievement_leaderboard: {
				Args: { p_context?: string; p_limit?: number };
				Returns: {
					achievement_count: number;
					avatar_url: string;
					rank: number;
					student_id: string;
					student_name: string;
					total_points: number;
				}[];
			};
			get_allowed_recipients: {
				Args: { p_user_id: string };
				Returns: {
					avatar_url: string;
					full_name: string;
					relationship: string;
					role: string;
					user_id: string;
				}[];
			};
			get_assessment_worksheet_for_student: { Args: { p_worksheet_id: string }; Returns: Json };
			get_assignment_completion_stats: {
				Args: { p_assignment_id: string };
				Returns: {
					avg_views_per_student: number;
					completion_rate: number;
					students_completed: number;
					students_viewed: number;
					total_target_students: number;
					total_views: number;
				}[];
			};
			get_carnet_by_token: { Args: { p_token: string }; Returns: Json };
			get_class_course_by_share_token: { Args: { p_token: string }; Returns: Json };
			get_class_journal_by_share_token: { Args: { p_token: string }; Returns: Json };
			get_classes_by_user_grade: {
				Args: Record<PropertyKey, never>;
				Returns: {
					id: string;
					name: string;
				}[];
			};
			get_consent_info: { Args: { p_token: string }; Returns: Json };
			get_conversation_participants: {
				Args: { p_conversation_id: string };
				Returns: {
					avatar_url: string;
					firstname: string;
					joined_at: string;
					last_read_at: string;
					lastname: string;
					user_id: string;
				}[];
			};
			get_course_document_by_share_token: {
				Args: { p_document_id: string; p_token: string };
				Returns: Json;
			};
			get_course_worksheet_by_share_token: {
				Args: { p_token: string; p_worksheet_id: string };
				Returns: Json;
			};
			get_cycle_for_grade: { Args: { p_grade: string }; Returns: string };
			get_database_stats: { Args: Record<PropertyKey, never>; Returns: Json };
			get_deck_stats: {
				Args: { p_deck_id: string; p_user_id: string };
				Returns: {
					due_count: number;
					learning_count: number;
					new_count: number;
					review_count: number;
					total_cards: number;
				}[];
			};
			get_due_cards_for_deck: {
				Args: { p_all?: boolean; p_deck_id: string; p_user_id: string };
				Returns: {
					card_id: string;
					card_type: string;
					difficulty: number;
					next_review: string;
					stability: number;
					state: string;
					template_id: string;
				}[];
			};
			get_error_stats: {
				Args: { p_hours?: number };
				Returns: {
					critical_errors: number;
					errors_last_hour: number;
					most_common_error_type: string;
					total_errors: number;
					unique_errors: number;
					unresolved_errors: number;
				}[];
			};
			get_exercise_completion_stats: {
				Args: { p_exercise_id: string };
				Returns: {
					average_view_count: number;
					completed_count: number;
					completion_percentage: number;
					in_progress_count: number;
					not_started_count: number;
					total_assignments: number;
					total_students: number;
					total_viewed: number;
				}[];
			};
			get_flagged_messages_for_teacher: {
				Args: { p_limit?: number };
				Returns: {
					conversation_id: string;
					conversation_name: string;
					created_at: string;
					deleted_at: string;
					deleted_by_moderation: boolean;
					flag_reason: string;
					id: string;
					is_group: boolean;
					plain_text: string;
					sender_firstname: string;
					sender_lastname: string;
				}[];
			};
			get_friend_ids: {
				Args: { p_user_id: string };
				Returns: {
					friend_id: string;
				}[];
			};
			get_journal_homework_completion_counts: {
				Args: { p_entry_id: string };
				Returns: {
					done_count: number;
					homework_id: string;
					student_count: number;
				}[];
			};
			get_lesson_calendar: { Args: { p_token_hash: string }; Returns: Json };
			get_match_state: { Args: { p_match_id: string }; Returns: Json };
			get_mathemo_user_rank: {
				Args: { p_user_id: string };
				Returns: {
					total_players: number;
					user_rank: number;
					user_score: number;
				}[];
			};
			get_message_attachments: {
				Args: { p_message_id: string };
				Returns: {
					created_at: string;
					file_name: string;
					file_size: number;
					file_type: string;
					id: string;
					public_url: string;
					uploaded_by: string;
					uploader_firstname: string;
					uploader_lastname: string;
				}[];
			};
			get_message_context_for_moderation: {
				Args: { p_before_count?: number; p_message_id: string };
				Returns: {
					content: Json;
					conversation_id: string;
					created_at: string;
					id: string;
					is_reported_message: boolean;
					plain_text: string;
					sender_avatar_url: string;
					sender_firstname: string;
					sender_id: string;
					sender_lastname: string;
				}[];
			};
			get_message_details: {
				Args: { p_message_id: string; p_user_id: string };
				Returns: {
					attachments: Json;
					content: Json;
					edited_at: string;
					in_conversation: boolean;
					is_group_message: boolean;
					is_starred: boolean;
					message_id: string;
					parent_message_id: string;
					plain_text: string;
					read_at: string;
					recipient_count: number;
					recipients: Json;
					sender_avatar_url: string;
					sender_id: string;
					sender_name: string;
					sender_role: string;
					sent_at: string;
					status: string;
					subject: string;
					thread_root_id: string;
				}[];
			};
			get_message_reaction_counts: {
				Args: { p_message_id: string };
				Returns: {
					count: number;
					emoji: string;
					user_reacted: boolean;
				}[];
			};
			get_message_thread: {
				Args: { p_thread_root_id: string; p_user_id: string };
				Returns: {
					content: Json;
					edited_at: string;
					level: number;
					message_id: string;
					parent_message_id: string;
					sender_avatar_url: string;
					sender_id: string;
					sender_name: string;
					sent_at: string;
					subject: string;
				}[];
			};
			get_messages_paginated: {
				Args: {
					p_before_id?: string;
					p_before_timestamp?: string;
					p_conversation_id: string;
					p_limit?: number;
				};
				Returns: {
					content: Json;
					conversation_id: string;
					created_at: string;
					deleted_at: string;
					edited_at: string;
					id: string;
					is_flagged: boolean;
					plain_text: string;
					sender_avatar_url: string;
					sender_firstname: string;
					sender_id: string;
					sender_lastname: string;
				}[];
			};
			get_minesweeper_reference_time: {
				Args: { p_cycle: string; p_difficulty: string };
				Returns: number;
			};
			get_my_carnet: { Args: Record<PropertyKey, never>; Returns: Json };
			get_my_error_reports: {
				Args: Record<PropertyKey, never>;
				Returns: {
					assignment_id: string;
					assignment_title: string;
					created_at: string;
					description: string;
					exercise_position: number;
					id: string;
					response: string;
					status: string;
					updated_at: string;
					worksheet_exercise_id: string;
					worksheet_id: string;
					worksheet_title: string;
				}[];
			};
			get_my_journal_homework: {
				Args: { p_since: string };
				Returns: {
					class_grade: string;
					class_id: string;
					class_name: string;
					content: string;
					display_order: number;
					done_at: string;
					due_date: string;
					entry_date: string;
					entry_id: string;
					entry_published: boolean;
					homework_id: string;
				}[];
			};
			get_my_journal_homework_worksheets: {
				Args: { p_homework_ids: string[] };
				Returns: {
					assignment_id: string;
					exercise_ids: string[];
					homework_id: string;
					worksheet_id: string;
				}[];
			};
			get_my_series_assignments: {
				Args: Record<PropertyKey, never>;
				Returns: {
					created_at: string;
					due_date: string;
					id: string;
					note: string;
					series_id: string;
					title: string;
				}[];
			};
			get_next_export_counter: {
				Args: { p_class_id: string; p_export_date: string };
				Returns: number;
			};
			get_next_riddle_attempt_number: {
				Args: { p_riddle_id: string; p_student_id: string };
				Returns: number;
			};
			get_peer_profiles: {
				Args: { p_user_ids: string[] };
				Returns: {
					avatar_url: string;
					firstname: string;
					full_name: string;
					id: string;
					lastname: string;
					role: Database['public']['Enums']['user_role'];
				}[];
			};
			get_pending_reports_count: { Args: Record<PropertyKey, never>; Returns: number };
			get_private_lesson_invitation: { Args: { p_token: string }; Returns: Json };
			get_private_messages_unread_count: { Args: { p_user_id: string }; Returns: number };
			get_public_construction: {
				Args: { p_id: string };
				Returns: {
					created_at: string;
					description: string;
					dsl_script: string;
					id: string;
					title: string;
					updated_at: string;
				}[];
			};
			get_public_constructions: {
				Args: Record<PropertyKey, never>;
				Returns: {
					created_at: string;
					description: string;
					grade: string;
					group_label: string;
					id: string;
					rank: number;
					title: string;
					updated_at: string;
				}[];
			};
			get_reaction_users: {
				Args: { p_emoji: string; p_message_id: string };
				Returns: {
					avatar_url: string;
					created_at: string;
					firstname: string;
					lastname: string;
					user_id: string;
				}[];
			};
			get_reports_for_moderation: {
				Args: { p_limit?: number; p_offset?: number; p_status?: string };
				Returns: {
					conversation_id: string;
					conversation_name: string;
					created_at: string;
					details: string;
					message_content: Json;
					message_created_at: string;
					message_id: string;
					message_plain_text: string;
					reason: string;
					report_id: string;
					reported_by: string;
					reporter_firstname: string;
					reporter_lastname: string;
					review_notes: string;
					reviewed_at: string;
					reviewed_by: string;
					reviewer_firstname: string;
					reviewer_lastname: string;
					sender_avatar_url: string;
					sender_firstname: string;
					sender_id: string;
					sender_lastname: string;
					status: string;
				}[];
			};
			get_riddle_of_the_day: { Args: { p_date?: string }; Returns: string };
			get_series_items_for_launch: { Args: { p_series_id: string }; Returns: Json };
			get_shared_exercise: {
				Args: { p_token: string };
				Returns: {
					category: string;
					computed_grades: string[];
					created_at: string;
					created_by: string;
					distribution_mode: string;
					extra_grades: string[];
					generic_functions: string[];
					id: string;
					is_public: boolean;
					off_programme: boolean;
					resources: Json;
					search_indexed: boolean;
					shared: Json;
					slug: string;
					source: string;
					source_type_id: string;
					themes: Json;
					title: string;
					translations: Json;
					updated_at: string;
					variations: Json;
				}[];
			};
			get_shop_item_detail: {
				Args: { p_student_id: string; p_template_id: string };
				Returns: Json;
			};
			get_shop_items: {
				Args: {
					p_active_only?: boolean;
					p_category?: string;
					p_limit?: number;
					p_offset?: number;
					p_rarity?: string;
					p_search?: string;
					p_sort_by?: string;
					p_sort_order?: string;
					p_student_id: string;
				};
				Returns: {
					items: Json;
					total_count: number;
				}[];
			};
			get_staff_directory: {
				Args: Record<PropertyKey, never>;
				Returns: {
					avatar_url: string;
					firstname: string;
					full_name: string;
					id: string;
					lastname: string;
					role: Database['public']['Enums']['user_role'];
				}[];
			};
			get_student_exercises: {
				Args: { p_student_id: string };
				Returns: {
					assigned_at: string;
					assigned_by_name: string;
					assignment_id: string;
					assignment_type: string;
					completed_at: string;
					distribution_mode: string;
					exercise_id: string;
					exercise_title: string;
					grades: string[];
					last_viewed_at: string;
					notes: string;
					optional_deadline: string;
					shared: Json;
					tags: string[];
					variations: Json;
					view_count: number;
				}[];
			};
			get_student_week_best: {
				Args: { p_school_id: string; p_student_id: string };
				Returns: {
					best_theoretical_reward: number;
					week_end: string;
					week_start: string;
				}[];
			};
			get_students_in_class: {
				Args: { class_uuid: string };
				Returns: {
					student_id: string;
				}[];
			};
			get_students_in_class_by_grade: {
				Args: { target_class_id: string };
				Returns: {
					avatar_url: string;
					firstname: string;
					friendship_status: string;
					full_name: string;
					id: string;
					lastname: string;
					role: string;
				}[];
			};
			get_teacher_assignment_stats: {
				Args: Record<PropertyKey, never>;
				Returns: {
					active_assignments: number;
					class_assignments: number;
					public_assignments: number;
					student_assignments: number;
					total_assignments: number;
					total_completions: number;
					unique_students_engaged: number;
				}[];
			};
			get_teacher_classes_for_messaging: {
				Args: Record<PropertyKey, never>;
				Returns: {
					class_id: string;
					class_name: string;
					student_count: number;
				}[];
			};
			get_teacher_classes_with_data: {
				Args: { p_is_test_mode?: boolean };
				Returns: {
					created_at: string;
					description: string;
					google_classroom_course_id: string;
					id: string;
					is_active: boolean;
					join_code: string;
					name: string;
					schedules: Json;
					student_count: number;
					updated_at: string;
				}[];
			};
			get_teacher_classes_with_students: {
				Args: { p_is_test_mode?: boolean };
				Returns: {
					created_at: string;
					description: string;
					id: string;
					is_active: boolean;
					join_code: string;
					name: string;
					students: Json;
					updated_at: string;
				}[];
			};
			get_tournament_details: {
				Args: { p_tournament_id: string };
				Returns: {
					creator_id: string;
					description: string;
					difficulty: string;
					end_date: string;
					games_played: number;
					id: string;
					name: string;
					participant_count: number;
					podium_places: number;
					podium_rewards: Json;
					start_date: string;
					status: string;
					top_x_games: number;
				}[];
			};
			get_trade_offered_cards: {
				Args: { p_trade_id: string };
				Returns: {
					card_id: string;
					instance_id: string;
				}[];
			};
			get_unread_count: { Args: { p_conversation_id: string; p_user_id: string }; Returns: number };
			get_user_conversations: {
				Args: { p_user_id?: string };
				Returns: {
					class_id: string;
					conversation_id: string;
					is_group: boolean;
					is_muted: boolean;
					last_message_at: string;
					last_message_preview: string;
					name: string;
					other_user_avatar_url: string;
					other_user_firstname: string;
					other_user_id: string;
					other_user_lastname: string;
					participant_count: number;
					unread_count: number;
				}[];
			};
			get_user_inbox: {
				Args: {
					p_folder_id?: string;
					p_limit?: number;
					p_offset?: number;
					p_status?: string;
					p_user_id: string;
				};
				Returns: {
					attachment_count: number;
					content: Json;
					has_attachments: boolean;
					in_conversation: boolean;
					is_group_message: boolean;
					is_starred: boolean;
					message_id: string;
					plain_text: string;
					read_at: string;
					recipient_count: number;
					sender_avatar_url: string;
					sender_id: string;
					sender_name: string;
					sent_at: string;
					status: string;
					subject: string;
				}[];
			};
			get_user_moderation_history: {
				Args: { p_limit?: number; p_user_id: string };
				Returns: {
					action: string;
					created_at: string;
					id: string;
					metadata: Json;
					moderator_id: string;
					moderator_name: string;
					reason: string;
					target_id: string;
					target_type: string;
				}[];
			};
			get_user_sent_messages: {
				Args: { p_limit?: number; p_offset?: number; p_user_id: string };
				Returns: {
					content: Json;
					has_attachments: boolean;
					in_conversation: boolean;
					is_group_message: boolean;
					message_id: string;
					plain_text: string;
					recipient_count: number;
					recipients: Json;
					sent_at: string;
					subject: string;
				}[];
			};
			get_user_status: {
				Args: { user_id: string };
				Returns: Database['public']['Enums']['user_status'];
			};
			get_whiteboard_templates: {
				Args: { p_category?: Database['public']['Enums']['whiteboard_template_category'] };
				Returns: {
					category: Database['public']['Enums']['whiteboard_template_category'];
					created_at: string;
					description: string;
					id: string;
					is_system: boolean;
					name: string;
					page_data: Json;
					thumbnail: string;
				}[];
			};
			get_worksheet_by_share_token: {
				Args: { p_token: string; p_worksheet_id: string };
				Returns: Json;
			};
			grade_ancestors: { Args: { p_grade: string }; Returns: string[] };
			grand_prix_answer: {
				Args: { p_correct: boolean; p_position: number; p_race_id: string; p_student_id: string };
				Returns: Json;
			};
			grand_prix_answer_context: {
				Args: { p_position: number; p_race_id: string; p_student_id: string };
				Returns: Json;
			};
			grand_prix_flag: {
				Args: {
					p_context: Json;
					p_description: string;
					p_position: number;
					p_race_id: string;
					p_student_id: string;
					p_title: string;
				};
				Returns: Json;
			};
			grand_prix_join: {
				Args: { p_names: string[]; p_race_id: string; p_student_id: string };
				Returns: Json;
			};
			grand_prix_start: { Args: { p_race_id: string; p_teacher_id: string }; Returns: Json };
			grand_prix_stop: { Args: { p_race_id: string; p_teacher_id: string }; Returns: Json };
			grant_parental_consent: {
				Args: { p_ip?: unknown; p_token: string; p_user_agent?: string };
				Returns: Json;
			};
			grant_specific_vip_card: {
				Args: { p_card_id: string; p_count?: number; p_student_id: string };
				Returns: Json;
			};
			grant_vip_cards_after_action: {
				Args: {
					p_action_instance_id: string;
					p_award_card_ids: string[];
					p_award_metadata?: Json;
					p_discard_ids: string[];
					p_discard_metadata?: Json;
					p_source: string;
					p_student_id: string;
				};
				Returns: Json;
			};
			had_class_access_to_assignment: { Args: { p_assignment_id: string }; Returns: boolean };
			has_full_access: { Args: { p_user_id: string }; Returns: boolean };
			has_individual_assignment: { Args: { p_assignment_id: string }; Returns: boolean };
			has_pending_request_from: { Args: { p_requester_id: string }; Returns: boolean };
			has_proposal_on_listing: {
				Args: { p_listing_id: string; p_user_id: string };
				Returns: boolean;
			};
			hidden_assessment_worksheets: { Args: { p_ids: string[] }; Returns: string[] };
			i_have_full_access: { Args: Record<PropertyKey, never>; Returns: boolean };
			increment_rate_limit: { Args: { p_expires_at: string; p_key: string }; Returns: number };
			initialize_default_categories: { Args: { p_class_id: string }; Returns: undefined };
			insert_tutor_messages: {
				Args: { p_conversation_id: string; p_messages: Json; p_user_id: string };
				Returns: Json;
			};
			is_admin: { Args: Record<PropertyKey, never>; Returns: boolean };
			is_assignment_creator: { Args: { p_assignment_id: string }; Returns: boolean };
			is_blockly_exercise_assigned_to_me: { Args: { p_exercise_id: string }; Returns: boolean };
			is_class_member: { Args: { p_class_id: string }; Returns: boolean };
			is_class_student: { Args: { p_class_id: string }; Returns: boolean };
			is_class_teacher: { Args: { p_class_id: string }; Returns: boolean };
			is_classmate: { Args: { p_class_id: string }; Returns: boolean };
			is_conversation_participant: {
				Args: { p_conversation_id: string; p_user_id: string };
				Returns: boolean;
			};
			is_evaluation_owner: { Args: { p_evaluation_id: string }; Returns: boolean };
			is_file_assigned_to_student: { Args: { p_file_id: string }; Returns: boolean };
			is_friend: { Args: { p_user_id: string }; Returns: boolean };
			is_in_assigned_class: { Args: { p_assignment_id: string }; Returns: boolean };
			is_kanban_board_member: { Args: { p_board_id: string; p_user_id: string }; Returns: boolean };
			is_my_student: { Args: { p_student_id: string }; Returns: boolean };
			is_notebook_assigned_to_student: { Args: { p_notebook_id: string }; Returns: boolean };
			is_riddle_assigned_to_student: {
				Args: { p_riddle_id: string; p_student_id: string };
				Returns: boolean;
			};
			is_riddle_of_the_day: { Args: { p_riddle_id: string }; Returns: boolean };
			is_series_owner: { Args: { p_series_id: string }; Returns: boolean };
			is_student: { Args: Record<PropertyKey, never>; Returns: boolean };
			is_student_friend: { Args: { p_user_id: string }; Returns: boolean };
			is_student_in_class: { Args: { p_class_id: string }; Returns: boolean };
			is_teacher: { Args: Record<PropertyKey, never>; Returns: boolean };
			is_teacher_for_shared_coursework: {
				Args: { p_shared_coursework_id: string };
				Returns: boolean;
			};
			is_teacher_of_class: { Args: { p_class_id: string }; Returns: boolean };
			is_teacher_of_student: { Args: { p_student_id: string }; Returns: boolean };
			is_teacher_or_admin: { Args: Record<PropertyKey, never>; Returns: boolean };
			is_unreleased_assessment_worksheet: { Args: { p_worksheet_id: string }; Returns: boolean };
			is_user_restricted: {
				Args: { p_conversation_id?: string; p_user_id: string };
				Returns: boolean;
			};
			is_valid_grade_array: { Args: { grades: string[] }; Returns: boolean };
			issue_parent_carnet_link: {
				Args: { p_contact_id: string; p_expires_at: string; p_token_hash: string };
				Returns: boolean;
			};
			join_multiplayer_queue: {
				Args: { p_difficulty: string; p_match_type?: string };
				Returns: Json;
			};
			journal_session_end_at: { Args: { p_class_id: string; p_date: string }; Returns: string };
			latest_exercise_versions: {
				Args: { p_exercise_ids: string[] };
				Returns: {
					created_at: string;
					created_by: string;
					exercise_id: string;
					generic_functions: string[] | null;
					id: string;
					note: string | null;
					number: number;
					shared: Json | null;
					updated_at: string;
					variations: Json | null;
				}[];
				SetofOptions: {
					from: '*';
					to: 'exercise_versions';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			latest_ready_worksheet_version: { Args: { p_worksheet_id: string }; Returns: string };
			leave_multiplayer_queue: { Args: Record<PropertyKey, never>; Returns: Json };
			link_chapter_to_template: {
				Args: { p_chapter_id: string; p_template_id: string };
				Returns: undefined;
			};
			list_expired_bug_reports: {
				Args: { p_limit?: number };
				Returns: {
					id: string;
					screenshot_path: string;
					storage_paths: string[];
					user_id: string;
				}[];
			};
			list_orphan_message_attachment_files: {
				Args: { p_limit?: number };
				Returns: {
					name: string;
				}[];
			};
			lock_cards: {
				Args: {
					p_card_ids: string[];
					p_entity_id: string;
					p_lock_type: string;
					p_student_id: string;
				};
				Returns: boolean;
			};
			log_moderation_action: {
				Args: {
					p_action: string;
					p_metadata?: Json;
					p_reason?: string;
					p_target_id: string;
					p_target_type: string;
				};
				Returns: string;
			};
			mark_checkpoint_hint_revealed: {
				Args: { p_cell_id: string; p_notebook_id: string };
				Returns: {
					attempt_count: number;
					cell_id: string;
					error_message: string | null;
					first_attempted_at: string | null;
					hint_revealed: boolean;
					notebook_id: string;
					ran_at: string;
					status: string;
					succeeded_at: string | null;
					user_id: string;
				};
				SetofOptions: {
					from: '*';
					to: 'python_notebook_checkpoint_runs';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			mark_conversation_read: {
				Args: { p_conversation_id: string; p_message_id?: string; p_user_id: string };
				Returns: undefined;
			};
			mark_message_as_read: {
				Args: { p_message_id: string; p_user_id: string };
				Returns: undefined;
			};
			marketplace_hidden_creators: { Args: { p_school_id: string }; Returns: string[] };
			mathou_decoration_catalog: {
				Args: { p_decoration: string };
				Returns: {
					label: string;
					price: number;
				}[];
			};
			mathou_decoration_slot: { Args: { p_decoration: string }; Returns: string };
			messagerie_dans_une_conversation: {
				Args: { p_message_id: string; p_user_id: string };
				Returns: boolean;
			};
			messagerie_nom_affiche: {
				Args: { p_firstname: string; p_full_name: string; p_lastname: string };
				Returns: string;
			};
			minesweeper_scoped_leaderboard: {
				Args: { p_limit?: number; p_scope: string };
				Returns: {
					avatar_url: string;
					avg_top_10: number;
					firstname: string;
					is_me: boolean;
					is_teacher: boolean;
					rank: number;
					top_games_count: number;
					total_points: number;
					user_id: string;
				}[];
			};
			minimize_account_audit_logs: { Args: { p_user_id: string }; Returns: number };
			move_class_lesson: {
				Args: {
					p_date: string;
					p_end: string;
					p_following?: boolean;
					p_lesson_id: string;
					p_start: string;
				};
				Returns: number;
			};
			move_message_to_folder: {
				Args: { p_folder_id: string; p_message_id: string; p_user_id: string };
				Returns: undefined;
			};
			my_point_badges: {
				Args: { p_point_ids: string[] };
				Returns: {
					badge: string;
					point_id: string;
				}[];
			};
			my_school: { Args: Record<PropertyKey, never>; Returns: string };
			next_curriculum_point_code: { Args: { p_grade: string }; Returns: string };
			normalize_grade_array: { Args: { input_grades: string[] }; Returns: string[] };
			normalize_grade_value: { Args: { input_grade: string }; Returns: string };
			pay_mathou_milestones: {
				Args: { p_names?: Json; p_student_id: string };
				Returns: {
					delta: number;
					notion_id: string;
					reason: string;
				}[];
			};
			peages_school_leaderboard: {
				Args: { p_limit?: number };
				Returns: {
					firstname: string;
					is_me: boolean;
					rank: number;
					wins: number;
				}[];
			};
			polonais_duels_purge: { Args: Record<PropertyKey, never>; Returns: number };
			polonais_duels_settle: { Args: { p_duel_ids: string[] }; Returns: number };
			process_achievement_event: {
				Args: { p_event_data?: Json; p_event_type: string; p_student_id: string };
				Returns: Json;
			};
			promote_user_to_admin: { Args: { user_email: string }; Returns: undefined };
			published_point_templates: { Args: { p_point_ids: string[] }; Returns: Json };
			purchase_vip_card: { Args: { p_card_id: string; p_student_id: string }; Returns: Json };
			purge_czar_battles: { Args: Record<PropertyKey, never>; Returns: number };
			purge_grand_prix_races: { Args: Record<PropertyKey, never>; Returns: number };
			purge_trace_answers: { Args: Record<PropertyKey, never>; Returns: number };
			purge_web_vital_samples: { Args: Record<PropertyKey, never>; Returns: number };
			rag_hybrid_search: {
				Args: {
					filter_grades?: string[];
					filter_topics?: string[];
					fts_weight?: number;
					match_count?: number;
					query_embedding: string;
					query_text: string;
					vector_weight?: number;
				};
				Returns: {
					chunk_content: string;
					chunk_id: string;
					combined_score: number;
					document_id: string;
					document_title: string;
				}[];
			};
			recalculate_minesweeper_reference_times: {
				Args: Record<PropertyKey, never>;
				Returns: {
					cycle: string;
					difficulty: string;
					new_time: number;
					old_time: number;
					sample_count: number;
					updated: boolean;
				}[];
			};
			record_beast_victory: {
				Args: { p_beast_id: string; p_beast_name?: string; p_student_id: string };
				Returns: {
					cap_reached: boolean;
					paid: number;
				}[];
			};
			record_game_reward: {
				Args: {
					p_game_id: string;
					p_game_type: string;
					p_school_id: string;
					p_student_id: string;
					p_theoretical_reward: number;
				};
				Returns: {
					actual_reward: number;
					is_first_win: boolean;
					week_best_reward: number;
				}[];
			};
			record_listing_view: { Args: { p_listing_id: string; p_user_id: string }; Returns: Json };
			record_listing_views_batch: {
				Args: { p_listing_ids: string[]; p_user_id: string };
				Returns: Json;
			};
			record_minesweeper_loss: {
				Args: { p_game_id: string; p_grid_state: Json };
				Returns: {
					success: boolean;
				}[];
			};
			record_student_visit: { Args: { p_student_id: string; p_today: string }; Returns: string };
			redistribute_tournament_rewards: {
				Args: { p_tournament_id: string };
				Returns: {
					rewards_distributed: number;
					success: boolean;
				}[];
			};
			refresh_achievement_stats: { Args: Record<PropertyKey, never>; Returns: undefined };
			refresh_achievement_stats_if_needed: {
				Args: { p_force?: boolean; p_max_changes?: number; p_max_staleness_minutes?: number };
				Returns: boolean;
			};
			refuse_parent_contact: { Args: { p_token: string }; Returns: Json };
			reject_vip_card: { Args: { p_instance_id: string; p_student_id: string }; Returns: Json };
			remove_student_vip_card: {
				Args: { p_card_id: string; p_student_id: string };
				Returns: boolean;
			};
			remove_vip_card: {
				Args: {
					p_card_id?: string;
					p_instance_id?: string;
					p_reason?: string;
					p_student_id: string;
				};
				Returns: Json;
			};
			remove_warnings_bulk: {
				Args: {
					p_academic_period_id: string;
					p_class_id: string;
					p_deletion_context?: Json;
					p_student_id: string;
					p_warning_types: string[];
				};
				Returns: Json;
			};
			reopen_school_year: { Args: { p_school_year_id: string }; Returns: Json };
			reorder_worksheet_exercises: {
				Args: { p_exercises: Json; p_worksheet_id: string };
				Returns: number;
			};
			reorder_worksheet_sections: {
				Args: { p_sections: Json; p_worksheet_id: string };
				Returns: number;
			};
			replace_lesson_calendar_link: { Args: { p_token_hash: string }; Returns: undefined };
			report_message: {
				Args: { p_details?: string; p_message_id: string; p_reason: string };
				Returns: string;
			};
			request_vip_card_activation: {
				Args: { p_instance_id: string; p_student_id: string };
				Returns: Json;
			};
			resolve_card_instances: {
				Args: { p_instance_ids: string[] };
				Returns: {
					card_id: string;
					instance_id: string;
				}[];
			};
			resolve_error: {
				Args: { p_error_log_id: string; p_notes: string; p_resolved_by: string };
				Returns: boolean;
			};
			resolve_error_by_signature: {
				Args: { p_error_signature: string; p_notes: string; p_resolved_by: string };
				Returns: number;
			};
			resolve_marketplace_participants: {
				Args: { p_user_ids: string[] };
				Returns: {
					avatar_url: string;
					display_name: string;
					id: string;
				}[];
			};
			resolve_open_class_by_code: { Args: { p_code: string }; Returns: string };
			resolve_short_link: { Args: { p_code: string }; Returns: string };
			resolve_student_login_email: { Args: { p_email: string }; Returns: string };
			resolve_tag_ids: {
				Args: { p_names: string[] };
				Returns: {
					id: string;
					name: string;
				}[];
			};
			restore_vip_card_instance: {
				Args: {
					p_expected_used_at: string;
					p_instance_id: string;
					p_snapshot: Json;
					p_student_id: string;
				};
				Returns: boolean;
			};
			review_report: {
				Args: {
					p_delete_message?: boolean;
					p_new_status: string;
					p_report_id: string;
					p_review_notes?: string;
				};
				Returns: undefined;
			};
			riddle_school_leaderboard: {
				Args: { p_limit?: number };
				Returns: {
					firstname: string;
					is_me: boolean;
					rank: number;
					riddles_completed: number;
					riddles_gidouilles: number;
					student_id: string;
				}[];
			};
			run_cleanup_all: { Args: Record<PropertyKey, never>; Returns: undefined };
			run_cleanup_expired_data: { Args: Record<PropertyKey, never>; Returns: undefined };
			run_daily_summaries: { Args: Record<PropertyKey, never>; Returns: undefined };
			run_recalculate_minesweeper_ref_times: {
				Args: Record<PropertyKey, never>;
				Returns: undefined;
			};
			run_retention_c11: { Args: Record<PropertyKey, never>; Returns: Json };
			run_weekly_best_bonuses: { Args: Record<PropertyKey, never>; Returns: undefined };
			run_weekly_rewards: { Args: Record<PropertyKey, never>; Returns: undefined };
			safe_time_zone: { Args: { p_tz: string }; Returns: string };
			same_school: { Args: { p_other: string }; Returns: boolean };
			save_blockly_exercise: {
				Args: {
					p_configuration: Json;
					p_id?: string;
					p_instructions: string;
					p_is_public: boolean;
					p_level: string;
					p_solution: Json;
					p_starter: Json;
					p_title: string;
				};
				Returns: string;
			};
			save_evaluation_task_grid: { Args: { p_rows: Json; p_task_id: string }; Returns: number };
			save_exercise_with_version: {
				Args: { p_content: Json; p_exercise_id: string; p_identity: Json; p_version_id?: string };
				Returns: {
					created_at: string;
					created_by: string;
					exercise_id: string;
					generic_functions: string[] | null;
					id: string;
					note: string | null;
					number: number;
					shared: Json | null;
					updated_at: string;
					variations: Json | null;
				};
				SetofOptions: {
					from: '*';
					to: 'exercise_versions';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			save_worksheet_classification: {
				Args: { p_fields: Json; p_notions?: string[]; p_worksheet_id: string };
				Returns: {
					archived_at: string | null;
					category: string | null;
					config: Json | null;
					created_at: string;
					created_by: string;
					custom_title: boolean;
					description: string | null;
					estimated_duration_minutes: number | null;
					grades: string[] | null;
					id: string;
					published_at: string | null;
					school_id: string | null;
					status: string;
					style_id: string | null;
					title: string;
					total_points: number | null;
					translations: Json | null;
					type: string;
					updated_at: string;
					version: number | null;
				}[];
				SetofOptions: {
					from: '*';
					to: 'worksheets';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			search_exercise_bank: {
				Args: {
					p_ascending?: boolean;
					p_category?: string;
					p_centre?: string;
					p_correction?: string;
					p_format?: string;
					p_level?: string;
					p_limit?: number;
					p_new_only?: boolean;
					p_node_ids?: string[];
					p_not_given_to?: string;
					p_offset?: number;
					p_only_mine?: boolean;
					p_search?: string;
					p_sort?: string;
					p_source_type?: string;
					p_tags?: string[];
					p_theme_ids?: string[];
					p_unranked?: boolean;
					p_year?: number;
				};
				Returns: {
					exercise_id: string;
					total_count: number;
				}[];
			};
			search_fold: { Args: { p_text: string }; Returns: string };
			search_peer_profiles: {
				Args: { p_query: string };
				Returns: {
					avatar_url: string;
					firstname: string;
					full_name: string;
					id: string;
					lastname: string;
					role: Database['public']['Enums']['user_role'];
				}[];
			};
			search_private_messages: {
				Args: {
					p_date_from?: string;
					p_date_to?: string;
					p_has_attachments?: boolean;
					p_limit?: number;
					p_offset?: number;
					p_query: string;
					p_search_in?: string;
					p_sender_name?: string;
					p_user_id: string;
				};
				Returns: {
					has_attachments: boolean;
					is_starred: boolean;
					message_id: string;
					plain_text: string;
					rank: number;
					sender_id: string;
					sender_name: string;
					sent_at: string;
					subject: string;
				}[];
			};
			search_resources: {
				Args: {
					p_grades?: string[];
					p_kinds?: string[];
					p_limit?: number;
					p_query: string;
					p_tags?: string[];
				};
				Returns: {
					grades: string[] | null;
					id: string | null;
					is_public: boolean | null;
					kind: string | null;
					owner_id: string | null;
					slug: string | null;
					status: string | null;
					subtitle: string | null;
					title: string | null;
					updated_at: string | null;
				}[];
				SetofOptions: {
					from: '*';
					to: 'resources';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			search_users_unaccent: {
				Args: { result_limit?: number; search_term: string };
				Returns: {
					class_ids: string[];
					created_at: string;
					email: string;
					firstname: string;
					grade: string;
					id: string;
					is_test: boolean;
					lastname: string;
					role: Database['public']['Enums']['user_role'];
					school_id: string;
					school_name: string;
					updated_at: string;
				}[];
			};
			sell_vip_card: { Args: { p_card_instance_id: string; p_student_id: string }; Returns: Json };
			send_private_message: {
				Args: {
					p_class_id?: string;
					p_content: Json;
					p_is_group_message?: boolean;
					p_parent_message_id?: string;
					p_recipient_ids: string[];
					p_sender_id: string;
					p_subject: string;
				};
				Returns: string;
			};
			set_class_group_members: {
				Args: { p_group_id: string; p_student_ids: string[] };
				Returns: {
					moved_student_id: string;
					previous_group_name: string;
				}[];
			};
			set_class_holidays: {
				Args: { p_academy?: string; p_class_id: string; p_holidays?: Json; p_mode: string };
				Returns: undefined;
			};
			set_journal_entry_homework: {
				Args: { p_entry_id: string; p_items: Json };
				Returns: {
					content: string;
					created_at: string;
					display_order: number;
					due_date: string | null;
					entry_id: string;
					id: string;
					updated_at: string;
				}[];
				SetofOptions: {
					from: '*';
					to: 'journal_entry_homework';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			set_journal_entry_homework_checked: {
				Args: { p_entry_id: string; p_expected_ids: string[]; p_items: Json };
				Returns: {
					content: string;
					created_at: string;
					display_order: number;
					due_date: string | null;
					entry_id: string;
					id: string;
					updated_at: string;
				}[];
				SetofOptions: {
					from: '*';
					to: 'journal_entry_homework';
					isOneToOne: false;
					isSetofReturn: true;
				};
			};
			set_mathou_collar: {
				Args: { p_collar: string; p_notion_id: string; p_student_id: string };
				Returns: Json;
			};
			set_mathou_decoration: {
				Args: { p_decoration: string; p_notion_id: string; p_student_id: string };
				Returns: Json;
			};
			set_mathou_glasses: {
				Args: { p_glasses: string; p_notion_id: string; p_student_id: string };
				Returns: Json;
			};
			set_mathou_hat: {
				Args: { p_hat: string; p_notion_id: string; p_student_id: string };
				Returns: Json;
			};
			set_parent_emails_stopped: {
				Args: { p_stopped: boolean; p_token: string };
				Returns: boolean;
			};
			set_riddle_of_the_day: {
				Args: { p_date: string; p_riddle_id: string; p_selected_by: string };
				Returns: string;
			};
			set_worksheet_assignment_groups: {
				Args: { p_assignment_id: string; p_groups: Json };
				Returns: undefined;
			};
			set_worn_avatar: { Args: { p_avatar: string; p_student_id: string }; Returns: Json };
			shared_coursework_is_restricted: {
				Args: { p_shared_coursework_id: string };
				Returns: boolean;
			};
			shares_tournament: { Args: { target_user_id: string }; Returns: boolean };
			soft_delete_message: { Args: { p_message_id: string }; Returns: undefined };
			soft_delete_warning: { Args: { p_warning_id: string }; Returns: boolean };
			srs_ensure_programme_card: {
				Args: { p_deck_id: string; p_template_id: string };
				Returns: boolean;
			};
			start_job_run: { Args: { p_job_name: string; p_metadata?: Json }; Returns: string };
			start_match: { Args: { p_match_id: string }; Returns: Json };
			start_tournament_game: {
				Args: { p_tournament_id: string };
				Returns: {
					game_id: string;
					game_number: number;
					seed: string;
				}[];
			};
			strip_worksheet_references: { Args: { p_content: string; p_ids: string[] }; Returns: string };
			student_assignment_view: {
				Args: { p_assignment_id: string };
				Returns: {
					guidance_level: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				}[];
			};
			student_assignment_views: {
				Args: { p_assignment_ids: string[] };
				Returns: {
					assignment_id: string;
					guidance_level: string;
					worksheet_track_id: string;
					worksheet_version_id: string;
				}[];
			};
			student_can_check_journal_homework: { Args: { p_homework_id: string }; Returns: boolean };
			student_can_read_evaluation: { Args: { p_evaluation_id: string }; Returns: boolean };
			student_can_read_series: { Args: { p_series_id: string }; Returns: boolean };
			student_can_report_worksheet_line: {
				Args: { p_assignment_id: string; p_line_id: string };
				Returns: boolean;
			};
			student_email_is_taken: { Args: { p_email: string; p_student_id: string }; Returns: boolean };
			student_former_departures: {
				Args: { p_assignment_id: string };
				Returns: {
					departed: boolean;
					left_at: string;
				}[];
			};
			student_has_direct_exercise_access: { Args: { p_exercise_id: string }; Returns: boolean };
			student_has_exercise_access:
				| { Args: { p_exercise_id: string }; Returns: boolean }
				| { Args: { p_exercise_id: string; p_student_id: string }; Returns: boolean };
			student_has_worksheet_access: { Args: { p_worksheet_id: string }; Returns: boolean };
			student_has_worksheet_line_access: { Args: { p_line_id: string }; Returns: boolean };
			student_has_worksheet_section_access: { Args: { p_section_id: string }; Returns: boolean };
			student_has_worksheet_version_access: { Args: { p_version_id: string }; Returns: boolean };
			student_reaches_worksheet_assignment: { Args: { p_assignment_id: string }; Returns: boolean };
			student_worksheet_line_labels: {
				Args: { p_assignment_id: string };
				Returns: {
					label: string;
					worksheet_exercise_id: string;
				}[];
			};
			student_worksheet_version_total_points: { Args: { p_version_id: string }; Returns: number };
			submit_riddle_attempt: {
				Args: {
					p_is_correct?: boolean;
					p_riddle_id: string;
					p_student_id: string;
					p_submitted_answer: Json;
				};
				Returns: {
					actual_reward: number;
					attempt_id: string;
					is_first_win: boolean;
					theoretical_reward: number;
					week_best_reward: number;
				}[];
			};
			tag_slug: { Args: { p_name: string }; Returns: string };
			teacher_owns_riddle: { Args: { p_riddle_id: string }; Returns: boolean };
			toggle_message_star: { Args: { p_message_id: string; p_user_id: string }; Returns: boolean };
			toggle_reaction: { Args: { p_emoji: string; p_message_id: string }; Returns: boolean };
			tournament_player_name: {
				Args: { p_student_id: string };
				Returns: {
					firstname: string;
					id: string;
				}[];
			};
			trace_answer_parts_valid: { Args: { p_parts: string[] }; Returns: boolean };
			trace_answers_cutoff: { Args: { p_today: string }; Returns: string };
			unaccent: { Args: { '': string }; Returns: string };
			unlock_cards: { Args: { p_entity_id: string }; Returns: number };
			unlock_specific_cards: { Args: { p_card_ids: string[]; p_entity_id: string }; Returns: Json };
			unreleased_assessment_worksheets: { Args: { p_ids: string[] }; Returns: string[] };
			update_achievement_progress: {
				Args: {
					p_achievement_id: string;
					p_context_key?: string;
					p_delta: number;
					p_student_id: string;
				};
				Returns: Json;
			};
			update_class_gidouilles: { Args: { p_class_id: string; p_delta: number }; Returns: number };
			update_game_state: {
				Args: {
					p_cells_revealed: number;
					p_flags_used: number;
					p_last_action?: Json;
					p_match_id: string;
					p_time_elapsed: number;
				};
				Returns: Json;
			};
			update_message_status: {
				Args: { p_message_id: string; p_status: string; p_user_id: string };
				Returns: undefined;
			};
			update_student_bonus: {
				Args: {
					p_class_id: string;
					p_created_by?: string;
					p_delta: number;
					p_reason?: string;
					p_student_id: string;
				};
				Returns: number;
			};
			update_student_competence_level: {
				Args: { p_math_competence_id: string; p_student_id: string };
				Returns: undefined;
			};
			update_student_gidouilles:
				| {
						Args: {
							p_class_id: string;
							p_created_by?: string;
							p_delta: number;
							p_reason?: string;
							p_student_id: string;
						};
						Returns: number;
				  }
				| { Args: { p_delta: number; p_student_id: string }; Returns: number };
			update_student_observable_state: {
				Args: { p_observable_id: string; p_student_id: string };
				Returns: undefined;
			};
			update_student_point_state: {
				Args: { p_point_id: string; p_student_id: string };
				Returns: undefined;
			};
			update_tutor_conversation_stats: {
				Args: {
					p_conversation_id: string;
					p_max_help_level: number;
					p_message_count: number;
					p_user_id: string;
				};
				Returns: Json;
			};
			upsert_2048_score: {
				Args: {
					p_reached_2048: boolean;
					p_reached_4096: boolean;
					p_score: number;
					p_user_id: string;
				};
				Returns: {
					best_score: number;
					games_played: number;
					is_new_best: boolean;
				}[];
			};
			upsert_checkpoint_run: {
				Args: {
					p_cell_id: string;
					p_error_message: string;
					p_notebook_id: string;
					p_status: string;
				};
				Returns: {
					attempt_count: number;
					cell_id: string;
					error_message: string | null;
					first_attempted_at: string | null;
					hint_revealed: boolean;
					notebook_id: string;
					ran_at: string;
					status: string;
					succeeded_at: string | null;
					user_id: string;
				};
				SetofOptions: {
					from: '*';
					to: 'python_notebook_checkpoint_runs';
					isOneToOne: true;
					isSetofReturn: false;
				};
			};
			upsert_error_occurrence: {
				Args: {
					p_error_log_id: string;
					p_error_signature: string;
					p_error_type: string;
					p_file_path: string;
					p_line_number: number;
					p_message: string;
					p_severity: string;
					p_url: string;
				};
				Returns: number;
			};
			upsert_mathemo_score: {
				Args: {
					p_found_first_try: boolean;
					p_score?: number;
					p_user_id: string;
					p_won: boolean;
					p_word_length: number;
				};
				Returns: {
					best_word_length: number;
					first_try_count: number;
					games_played: number;
					games_won: number;
					is_new_best_length: boolean;
					total_score: number;
				}[];
			};
			upsert_user_presence: { Args: { p_status: string; p_user_id: string }; Returns: undefined };
			use_2048_power: { Args: { p_power_type: string }; Returns: Json };
			use_detector: { Args: { p_game_id: string }; Returns: Json };
			use_hint: { Args: { p_game_id: string }; Returns: Json };
			use_item: {
				Args: { p_context: string; p_inventory_id: string; p_usage_data?: Json };
				Returns: Json;
			};
			use_mathemo_power: { Args: { p_power_type: string }; Returns: Json };
			use_minesweeper_undo: { Args: { p_game_id: string; p_grid_state: Json }; Returns: Json };
			use_vip_card: {
				Args: {
					p_card_id?: string;
					p_context?: string;
					p_instance_id?: string;
					p_metadata?: Json;
					p_student_id: string;
				};
				Returns: Json;
			};
			validate_1on1_chat_creation: {
				Args: { p_user1_id: string; p_user2_id: string };
				Returns: boolean;
			};
			validate_attachment_upload: {
				Args: { p_file_size: number; p_message_id: string; p_user_id: string };
				Returns: boolean;
			};
			validate_class_message_recipients: {
				Args: { class_uuid: string; sender_uuid: string };
				Returns: boolean;
			};
			validate_message_recipients: {
				Args: { recipient_uuids: string[]; sender_uuid: string };
				Returns: boolean;
			};
			validate_minesweeper_win: {
				Args: { p_difficulty: string; p_grid_state: Json };
				Returns: boolean;
			};
			validate_riddle_attempt: {
				Args: { p_attempt_id: string; p_is_correct: boolean };
				Returns: {
					actual_reward: number;
					is_first_win: boolean;
					success: boolean;
					theoretical_reward: number;
					week_best_reward: number;
				}[];
			};
			without_corrections: { Args: { p_value: Json }; Returns: Json };
			without_exercise_content: { Args: { p_worksheet: Json }; Returns: Json };
			worksheet_line_version_editable: { Args: { p_line_id: string }; Returns: boolean };
			worksheet_reader_payload: { Args: { p_worksheet_id: string }; Returns: Json };
			worksheet_track_line_labels: {
				Args: { p_track_id: string; p_version_id: string };
				Returns: {
					label: string;
					worksheet_exercise_id: string;
				}[];
			};
			worksheet_version_editable: { Args: { p_version_id: string }; Returns: boolean };
			worksheet_version_starts_in_main: { Args: { p_version_id: string }; Returns: boolean };
		};
		Enums: {
			consent_status: 'pending' | 'granted' | 'expired';
			difficulty_level: 'easy' | 'medium' | 'hard';
			exercise_type: 'multiple_choice' | 'free_response' | 'true_false' | 'fill_blank';
			kanban_tag_color: 'green' | 'yellow' | 'orange' | 'red' | 'purple' | 'blue' | 'sky' | 'gray';
			reward_event_type:
				| 'earned'
				| 'spent'
				| 'traded'
				| 'used'
				| 'expired'
				| 'unlocked'
				| 'purchased'
				| 'awarded'
				| 'removed';
			reward_type: 'gidouilles' | 'bonus' | 'vip_card' | 'achievement' | 'item' | 'warning';
			user_role: 'student' | 'teacher' | 'admin';
			user_status: 'pending' | 'approved' | 'rejected';
			whiteboard_template_category: 'geometry' | 'algebra' | 'graphs' | 'grids' | 'blank';
		};
		CompositeTypes: {
			[_ in never]: never;
		};
	};
};

type DatabaseWithoutInternals = Omit<Database, '__InternalSupabase'>;

type DefaultSchema = DatabaseWithoutInternals[Extract<keyof Database, 'public'>];

export type Tables<
	DefaultSchemaTableNameOrOptions extends
		| keyof (DefaultSchema['Tables'] & DefaultSchema['Views'])
		| { schema: keyof DatabaseWithoutInternals },
	TableName extends (DefaultSchemaTableNameOrOptions extends {
		schema: keyof DatabaseWithoutInternals;
	}
		? keyof (DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables'] &
				DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Views'])
		: never) = never
> = DefaultSchemaTableNameOrOptions extends { schema: keyof DatabaseWithoutInternals }
	? (DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables'] &
			DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Views'])[TableName] extends {
			Row: infer R;
		}
		? R
		: never
	: DefaultSchemaTableNameOrOptions extends keyof (DefaultSchema['Tables'] & DefaultSchema['Views'])
		? (DefaultSchema['Tables'] & DefaultSchema['Views'])[DefaultSchemaTableNameOrOptions] extends {
				Row: infer R;
			}
			? R
			: never
		: never;

export type TablesInsert<
	DefaultSchemaTableNameOrOptions extends
		keyof DefaultSchema['Tables'] | { schema: keyof DatabaseWithoutInternals },
	TableName extends (DefaultSchemaTableNameOrOptions extends {
		schema: keyof DatabaseWithoutInternals;
	}
		? keyof DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables']
		: never) = never
> = DefaultSchemaTableNameOrOptions extends { schema: keyof DatabaseWithoutInternals }
	? DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables'][TableName] extends {
			Insert: infer I;
		}
		? I
		: never
	: DefaultSchemaTableNameOrOptions extends keyof DefaultSchema['Tables']
		? DefaultSchema['Tables'][DefaultSchemaTableNameOrOptions] extends {
				Insert: infer I;
			}
			? I
			: never
		: never;

export type TablesUpdate<
	DefaultSchemaTableNameOrOptions extends
		keyof DefaultSchema['Tables'] | { schema: keyof DatabaseWithoutInternals },
	TableName extends (DefaultSchemaTableNameOrOptions extends {
		schema: keyof DatabaseWithoutInternals;
	}
		? keyof DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables']
		: never) = never
> = DefaultSchemaTableNameOrOptions extends { schema: keyof DatabaseWithoutInternals }
	? DatabaseWithoutInternals[DefaultSchemaTableNameOrOptions['schema']]['Tables'][TableName] extends {
			Update: infer U;
		}
		? U
		: never
	: DefaultSchemaTableNameOrOptions extends keyof DefaultSchema['Tables']
		? DefaultSchema['Tables'][DefaultSchemaTableNameOrOptions] extends {
				Update: infer U;
			}
			? U
			: never
		: never;

export type Enums<
	DefaultSchemaEnumNameOrOptions extends
		keyof DefaultSchema['Enums'] | { schema: keyof DatabaseWithoutInternals },
	EnumName extends (DefaultSchemaEnumNameOrOptions extends {
		schema: keyof DatabaseWithoutInternals;
	}
		? keyof DatabaseWithoutInternals[DefaultSchemaEnumNameOrOptions['schema']]['Enums']
		: never) = never
> = DefaultSchemaEnumNameOrOptions extends { schema: keyof DatabaseWithoutInternals }
	? DatabaseWithoutInternals[DefaultSchemaEnumNameOrOptions['schema']]['Enums'][EnumName]
	: DefaultSchemaEnumNameOrOptions extends keyof DefaultSchema['Enums']
		? DefaultSchema['Enums'][DefaultSchemaEnumNameOrOptions]
		: never;

export type CompositeTypes<
	PublicCompositeTypeNameOrOptions extends
		keyof DefaultSchema['CompositeTypes'] | { schema: keyof DatabaseWithoutInternals },
	CompositeTypeName extends (PublicCompositeTypeNameOrOptions extends {
		schema: keyof DatabaseWithoutInternals;
	}
		? keyof DatabaseWithoutInternals[PublicCompositeTypeNameOrOptions['schema']]['CompositeTypes']
		: never) = never
> = PublicCompositeTypeNameOrOptions extends { schema: keyof DatabaseWithoutInternals }
	? DatabaseWithoutInternals[PublicCompositeTypeNameOrOptions['schema']]['CompositeTypes'][CompositeTypeName]
	: PublicCompositeTypeNameOrOptions extends keyof DefaultSchema['CompositeTypes']
		? DefaultSchema['CompositeTypes'][PublicCompositeTypeNameOrOptions]
		: never;

export const Constants = {
	public: {
		Enums: {
			consent_status: ['pending', 'granted', 'expired'],
			difficulty_level: ['easy', 'medium', 'hard'],
			exercise_type: ['multiple_choice', 'free_response', 'true_false', 'fill_blank'],
			kanban_tag_color: ['green', 'yellow', 'orange', 'red', 'purple', 'blue', 'sky', 'gray'],
			reward_event_type: [
				'earned',
				'spent',
				'traded',
				'used',
				'expired',
				'unlocked',
				'purchased',
				'awarded',
				'removed'
			],
			reward_type: ['gidouilles', 'bonus', 'vip_card', 'achievement', 'item', 'warning'],
			user_role: ['student', 'teacher', 'admin'],
			user_status: ['pending', 'approved', 'rejected'],
			whiteboard_template_category: ['geometry', 'algebra', 'graphs', 'grids', 'blank']
		}
	}
} as const;
