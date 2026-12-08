"""مولّد تلقائياً — مكتبة mnemofy لـ APL.

مكتبة mnemofy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mnemofy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MNEMOFY_FUNCS = {
    "منيموفي_ارتيفاكتس_ASR_ينجين_معلومات": "mnemofy.artifacts.ASREngineInfo",
    "منيموفي_ارتيفاكتس_LLM_ينجين_معلومات": "mnemofy.artifacts.LLMEngineInfo",
    "منيموفي_ارتيفاكتس_إنشاء_ارتيفاكت_مانيفيست": "mnemofy.artifacts.create_artifact_manifest",
    "منيموفي_ارتيفاكتس_إنشاء_بروسيسينج_ميتاداتا": "mnemofy.artifacts.create_processing_metadata",
    "منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست": "mnemofy.artifacts.ArtifactManifest",
    "منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_أضف_ارتيفاكت": "mnemofy.artifacts.ArtifactManifest.add_artifact",
    "منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_إلى_جسون": "mnemofy.artifacts.ArtifactManifest.to_json",
    "منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_إلى_قاموس": "mnemofy.artifacts.ArtifactManifest.to_dict",
    "منيموفي_ارتيفاكتس_ارتيفاكت_معلومات": "mnemofy.artifacts.ArtifactInfo",
    "منيموفي_ارتيفاكتس_بروسيسينج_إعداد": "mnemofy.artifacts.ProcessingConfig",
    "منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا": "mnemofy.artifacts.ProcessingMetadata",
    "منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا_إلى_جسون": "mnemofy.artifacts.ProcessingMetadata.to_json",
    "منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا_إلى_قاموس": "mnemofy.artifacts.ProcessingMetadata.to_dict",
    "منيموفي_اناليسيس_اناليز_ارتيفاكتس_مانيفيست": "mnemofy.analysis.analyze_artifacts_manifest",
    "منيموفي_اناليسيس_اناليز_بروسيسينج_ميتاداتا": "mnemofy.analysis.analyze_processing_metadata",
    "منيموفي_اناليسيس_اناليز_موديل_بيرفورمانك": "mnemofy.analysis.analyze_model_performance",
    "منيموفي_اناليسيس_جد_بيست_موديل": "mnemofy.analysis.find_best_model",
    "منيموفي_اناليسيس_حمّل_شغّل_هيستوري": "mnemofy.analysis.load_run_history",
    "منيموفي_اناليسيس_ديسبلي_شغّل_كومباريسون": "mnemofy.analysis.display_run_comparison",
    "منيموفي_اناليسيس_شو_ريكومينداتيونس": "mnemofy.analysis.show_recommendations",
    "منيموفي_اناليسيس_كالكولات_بروسيسينج_كوست": "mnemofy.analysis.calculate_processing_cost",
    "منيموفي_اناليسيس_كومبار_ترانسكريبت_ميتاداتا": "mnemofy.analysis.compare_transcript_metadata",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير": "mnemofy.output_manager.OutputManager",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ارتيفاكتس_مانيفيست_مسار": "mnemofy.output_manager.OutputManager.get_artifacts_manifest_path",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_اوديو_مسار": "mnemofy.output_manager.OutputManager.get_audio_path",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ترانسكريبت_باثس": "mnemofy.output_manager.OutputManager.get_transcript_paths",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_تشانجيس_سجل_مسار": "mnemofy.output_manager.OutputManager.get_changes_log_path",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_موديل_اوار_ترانسكريبت_باثس": "mnemofy.output_manager.OutputManager.get_model_aware_transcript_paths",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ميتاداتا_مسار": "mnemofy.output_manager.OutputManager.get_metadata_path",
    "منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_نوتيس_مسار": "mnemofy.output_manager.OutputManager.get_notes_path",
    "منيموفي_اوديو_اوديو_يكستراكتور": "mnemofy.audio.AudioExtractor",
    "منيموفي_اوديو_اوديو_يكستراكتور_هل_سوبورتيد": "mnemofy.audio.AudioExtractor.is_supported",
    "منيموفي_اوديو_اوديو_يكستراكتور_يكستراكت_اوديو": "mnemofy.audio.AudioExtractor.extract_audio",
    "منيموفي_بيبيلين_بيبيلين_إعداد": "mnemofy.pipeline.PipelineConfig",
    "منيموفي_بيبيلين_بيبيلين_كونتيكست": "mnemofy.pipeline.PipelineContext",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين": "mnemofy.pipeline.TranscribePipeline",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_اكتب_ترانسكريبتس": "mnemofy.pipeline.TranscribePipeline.write_transcripts",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_اكتب_ميتاداتا_اند_مانيفيست": "mnemofy.pipeline.TranscribePipeline.write_metadata_and_manifest",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_جينيرات_نوتيس": "mnemofy.pipeline.TranscribePipeline.generate_notes",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_حمّل_ور_ترانسكريب": "mnemofy.pipeline.TranscribePipeline.load_or_transcribe",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_ديتيكت_ميتينج_نوع": "mnemofy.pipeline.TranscribePipeline.detect_meeting_type",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_سيليكت_موديل": "mnemofy.pipeline.TranscribePipeline.select_model",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_شغّل": "mnemofy.pipeline.TranscribePipeline.run",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_كلينوب_اند_سوماري": "mnemofy.pipeline.TranscribePipeline.cleanup_and_summary",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_نورماليز_اند_ريبير": "mnemofy.pipeline.TranscribePipeline.normalize_and_repair",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_يكستراكت_اوديو": "mnemofy.pipeline.TranscribePipeline.extract_audio",
    "منيموفي_بيبيلين_ترانسكريب_بيبيلين_ينيت_لم_ينجين": "mnemofy.pipeline.TranscribePipeline.init_llm_engine",
    "منيموفي_بيبيلين_فورمات_تشانجيس_سجل": "mnemofy.pipeline.format_changes_log",
    "منيموفي_ترانسكريبير_ترانسكريبت_تشانج": "mnemofy.transcriber.TranscriptChange",
    "منيموفي_ترانسكريبير_ترانسكريبير": "mnemofy.transcriber.Transcriber",
    "منيموفي_ترانسكريبير_ترانسكريبير_ترانسكريب": "mnemofy.transcriber.Transcriber.transcribe",
    "منيموفي_ترانسكريبير_ترانسكريبير_جلب_سيجمينتس": "mnemofy.transcriber.Transcriber.get_segments",
    "منيموفي_ترانسكريبير_ترانسكريبير_جلب_فول_نص": "mnemofy.transcriber.Transcriber.get_full_text",
    "منيموفي_ترانسكريبير_ترانسكريبير_ريبير_ترانسكريبت": "mnemofy.transcriber.Transcriber.repair_transcript",
    "منيموفي_ترانسكريبير_ترانسكريبير_نورماليز_ترانسكريبت": "mnemofy.transcriber.Transcriber.normalize_transcript",
    "منيموفي_ترانسكريبير_نورماليزاتيون_نتيجة": "mnemofy.transcriber.NormalizationResult",
    "منيموفي_توي_موديل_مينو_موديل_مينو": "mnemofy.tui.model_menu.ModelMenu",
    "منيموفي_توي_موديل_مينو_موديل_مينو_شو": "mnemofy.tui.model_menu.ModelMenu.show",
    "منيموفي_توي_موديل_مينو_هل_ينتيراكتيف_ينفيرونمينت": "mnemofy.tui.model_menu.is_interactive_environment",
    "منيموفي_توي_ميتينج_نوع_مينو_سيليكت_ميتينج_نوع": "mnemofy.tui.meeting_type_menu.select_meeting_type",
    "منيموفي_توي_ميتينج_نوع_مينو_ميتينج_نوع_مينو": "mnemofy.tui.meeting_type_menu.MeetingTypeMenu",
    "منيموفي_توي_ميتينج_نوع_مينو_ميتينج_نوع_مينو_شو": "mnemofy.tui.meeting_type_menu.MeetingTypeMenu.show",
    "منيموفي_ريساورسيس_جلب_جبو_معلومات": "mnemofy.resources.get_gpu_info",
    "منيموفي_ريساورسيس_جلب_كبو_معلومات": "mnemofy.resources.get_cpu_info",
    "منيموفي_ريساورسيس_جلب_ميموري_معلومات": "mnemofy.resources.get_memory_info",
    "منيموفي_ريساورسيس_ديتيكت_سيستيم_ريساورسيس": "mnemofy.resources.detect_system_resources",
    "منيموفي_ريساورسيس_سيستيم_ريساورسيس": "mnemofy.resources.SystemResources",
    "منيموفي_فورماتيرس_ترانسكريبت_فورماتير": "mnemofy.formatters.TranscriptFormatter",
    "منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_تكست": "mnemofy.formatters.TranscriptFormatter.to_txt",
    "منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_جسون": "mnemofy.formatters.TranscriptFormatter.to_json",
    "منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_سرت": "mnemofy.formatters.TranscriptFormatter.to_srt",
    "منيموفي_فورماتيرس_ثوانٍ_إلى_همس": "mnemofy.formatters.seconds_to_hms",
    "منيموفي_فورماتيرس_فاليدات_سيجمينت": "mnemofy.formatters.validate_segment",
    "منيموفي_كلاسيفير_ترانسكريبت_ريفيرينك": "mnemofy.classifier.TranscriptReference",
    "منيموفي_كلاسيفير_جراونديد_عنصر": "mnemofy.classifier.GroundedItem",
    "منيموفي_كلاسيفير_كلاسيفيكاتيون_نتيجة": "mnemofy.classifier.ClassificationResult",
    "منيموفي_كلاسيفير_ميتينج_نوع": "mnemofy.classifier.MeetingType",
    "منيموفي_كلاسيفير_هيوريستيك_كلاسيفير": "mnemofy.classifier.HeuristicClassifier",
    "منيموفي_كلاسيفير_هيوريستيك_كلاسيفير_ديتيكت_ميتينج_نوع": "mnemofy.classifier.HeuristicClassifier.detect_meeting_type",
    "منيموفي_كلاسيفير_يكستراكت_هيغ_سيجنال_سيجمينتس": "mnemofy.classifier.extract_high_signal_segments",
    "منيموفي_كلي_اناليز_ميتاداتا": "mnemofy.cli.analyze_metadata",
    "منيموفي_كلي_ترانسكريب": "mnemofy.cli.transcribe",
    "منيموفي_كلي_فيرسيون": "mnemofy.cli.version",
    "منيموفي_كلي_كومبار_رونس": "mnemofy.cli.compare_runs",
    "منيموفي_كلي_مين": "mnemofy.cli.main",
    "منيموفي_لم_أساس_LLM_خطأ": "mnemofy.llm.base.LLMError",
    "منيموفي_لم_أساس_أساس_LLM_ينجين": "mnemofy.llm.base.BaseLLMEngine",
    "منيموفي_لم_أساس_أساس_LLM_ينجين_جلب_موديل_اسم": "mnemofy.llm.base.BaseLLMEngine.get_model_name",
    "منيموفي_لم_أساس_أساس_LLM_ينجين_جينيرات_نوتيس": "mnemofy.llm.base.BaseLLMEngine.generate_notes",
    "منيموفي_لم_أساس_أساس_LLM_ينجين_ريبير_ترانسكريبت": "mnemofy.llm.base.BaseLLMEngine.repair_transcript",
    "منيموفي_لم_أساس_أساس_LLM_ينجين_كلاسيفي_ميتينج_نوع": "mnemofy.llm.base.BaseLLMEngine.classify_meeting_type",
    "منيموفي_لم_أساس_أساس_LLM_ينجين_هيلث_تشيك": "mnemofy.llm.base.BaseLLMEngine.health_check",
    "منيموفي_لم_إعداد_LLM_إعداد": "mnemofy.llm.config.LLMConfig",
    "منيموفي_لم_إعداد_إنشاء_يكسامبل_إعداد": "mnemofy.llm.config.create_example_config",
    "منيموفي_لم_إعداد_جلب_لم_إعداد": "mnemofy.llm.config.get_llm_config",
    "منيموفي_لم_إعداد_حمّل_إعداد_ملف": "mnemofy.llm.config.load_config_file",
    "منيموفي_لم_إعداد_حمّل_فروم_ينف": "mnemofy.llm.config.load_from_env",
    "منيموفي_لم_إعداد_فاليدات_ابي_مفتاح_سيكوريتي": "mnemofy.llm.config.validate_api_key_security",
    "منيموفي_لم_إعداد_ميرج_كونفيجس": "mnemofy.llm.config.merge_configs",
    "منيموفي_لم_جلب_لم_ينجين": "mnemofy.llm.get_llm_engine",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين": "mnemofy.llm.openai_engine.OpenAIEngine",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_جلب_موديل_اسم": "mnemofy.llm.openai_engine.OpenAIEngine.get_model_name",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_جينيرات_نوتيس": "mnemofy.llm.openai_engine.OpenAIEngine.generate_notes",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_ريبير_ترانسكريبت": "mnemofy.llm.openai_engine.OpenAIEngine.repair_transcript",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_كلاسيفي_ميتينج_نوع": "mnemofy.llm.openai_engine.OpenAIEngine.classify_meeting_type",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_هيلث_تشيك": "mnemofy.llm.openai_engine.OpenAIEngine.health_check",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين": "mnemofy.llm.ollama_engine.OllamaEngine",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_جلب_موديل_اسم": "mnemofy.llm.ollama_engine.OllamaEngine.get_model_name",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_جينيرات_نوتيس": "mnemofy.llm.ollama_engine.OllamaEngine.generate_notes",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_ريبير_ترانسكريبت": "mnemofy.llm.ollama_engine.OllamaEngine.repair_transcript",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_كلاسيفي_ميتينج_نوع": "mnemofy.llm.ollama_engine.OllamaEngine.classify_meeting_type",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_هيلث_تشيك": "mnemofy.llm.ollama_engine.OllamaEngine.health_check",
    "منيموفي_موديل_سيليكتور_جلب_موديل_تابل": "mnemofy.model_selector.get_model_table",
    "منيموفي_موديل_سيليكتور_جلب_موديل_سبيك": "mnemofy.model_selector.get_model_spec",
    "منيموفي_موديل_سيليكتور_ريكوميند_موديل": "mnemofy.model_selector.recommend_model",
    "منيموفي_موديل_سيليكتور_صفّي_كومباتيبل_موديلس": "mnemofy.model_selector.filter_compatible_models",
    "منيموفي_موديل_سيليكتور_قائمة_موديلس": "mnemofy.model_selector.list_models",
    "منيموفي_موديل_سيليكتور_موديل_سبيك": "mnemofy.model_selector.ModelSpec",
    "منيموفي_موديل_سيليكتور_موديل_سيليكتيون_خطأ": "mnemofy.model_selector.ModelSelectionError",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور": "mnemofy.notes.BasicNotesExtractor",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_اكتيون_عناصر": "mnemofy.notes.BasicNotesExtractor.extract_action_items",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_ديسيسيونس": "mnemofy.notes.BasicNotesExtractor.extract_decisions",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_كل": "mnemofy.notes.BasicNotesExtractor.extract_all",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_مينتيونس": "mnemofy.notes.BasicNotesExtractor.extract_mentions",
    "منيموفي_نوتيس_ثوانٍ_إلى_مس": "mnemofy.notes.seconds_to_mmss",
    "منيموفي_نوتيس_حمّل_جينجا_تيمبلات": "mnemofy.notes.load_jinja_template",
    "منيموفي_نوتيس_ريندير_ميتينج_نوتيس": "mnemofy.notes.render_meeting_notes",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور": "mnemofy.notes.StructuredNotesGenerator",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_جينيرات": "mnemofy.notes.StructuredNotesGenerator.generate",
    "منيموفي_نوتيس_نوت_جينيراتور": "mnemofy.notes.NoteGenerator",
    "منيموفي_نوتيس_نوت_جينيراتور_انوتات_سيجمينتس": "mnemofy.notes.NoteGenerator.annotate_segments",
    "منيموفي_نوتيس_نوت_جينيراتور_جينيرات_ماركدون": "mnemofy.notes.NoteGenerator.generate_markdown",
    "منيموفي_نوتيس_نوتيس_نمط": "mnemofy.notes.NotesMode",
}

MNEMOFY_CONSTS = {
    "منيموفي_توي_موديل_مينو_TYPE_تشيكينج": "mnemofy.tui.model_menu.TYPE_CHECKING",
    "منيموفي_كلاسيفير_ميتينج_نوع_DEMO": "mnemofy.classifier.MeetingType.DEMO",
    "منيموفي_كلاسيفير_ميتينج_نوع_TALK": "mnemofy.classifier.MeetingType.TALK",
    "منيموفي_كلاسيفير_ميتينج_نوع_برينستورم": "mnemofy.classifier.MeetingType.BRAINSTORM",
    "منيموفي_كلاسيفير_ميتينج_نوع_بلانينج": "mnemofy.classifier.MeetingType.PLANNING",
    "منيموفي_كلاسيفير_ميتينج_نوع_ديسكوفيري": "mnemofy.classifier.MeetingType.DISCOVERY",
    "منيموفي_كلاسيفير_ميتينج_نوع_ديسيجن": "mnemofy.classifier.MeetingType.DESIGN",
    "منيموفي_كلاسيفير_ميتينج_نوع_ستاتوس": "mnemofy.classifier.MeetingType.STATUS",
    "منيموفي_كلاسيفير_ميتينج_نوع_ونيونون": "mnemofy.classifier.MeetingType.ONEONONE",
    "منيموفي_كلاسيفير_ميتينج_نوع_ينسيدينت": "mnemofy.classifier.MeetingType.INCIDENT",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_افتراضي_BASE_URL": "mnemofy.llm.openai_engine.OpenAIEngine.DEFAULT_BASE_URL",
    "منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_افتراضي_MODEL": "mnemofy.llm.openai_engine.OpenAIEngine.DEFAULT_MODEL",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_افتراضي_BASE_URL": "mnemofy.llm.ollama_engine.OllamaEngine.DEFAULT_BASE_URL",
    "منيموفي_لم_ولاما_ينجين_ولاما_ينجين_افتراضي_MODEL": "mnemofy.llm.ollama_engine.OllamaEngine.DEFAULT_MODEL",
    "منيموفي_موديل_سيليكتور_TYPE_تشيكينج": "mnemofy.model_selector.TYPE_CHECKING",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_DATE_باتيرن": "mnemofy.notes.BasicNotesExtractor.DATE_PATTERN",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_NAME_باتيرن": "mnemofy.notes.BasicNotesExtractor.NAME_PATTERN",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_URL_باتيرن": "mnemofy.notes.BasicNotesExtractor.URL_PATTERN",
    "منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_رقم_باتيرن": "mnemofy.notes.BasicNotesExtractor.NUMBER_PATTERN",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_DATE_باتيرن": "mnemofy.notes.StructuredNotesGenerator.DATE_PATTERN",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_NAME_باتيرن": "mnemofy.notes.StructuredNotesGenerator.NAME_PATTERN",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_URL_باتيرن": "mnemofy.notes.StructuredNotesGenerator.URL_PATTERN",
    "منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_رقم_باتيرن": "mnemofy.notes.StructuredNotesGenerator.NUMBER_PATTERN",
}

IMPORT_MODULES = ['mnemofy', 'mnemofy.analysis', 'mnemofy.artifacts', 'mnemofy.audio', 'mnemofy.classifier', 'mnemofy.cli', 'mnemofy.formatters', 'mnemofy.llm', 'mnemofy.llm.base', 'mnemofy.llm.config', 'mnemofy.llm.ollama_engine', 'mnemofy.llm.openai_engine', 'mnemofy.model_selector', 'mnemofy.notes', 'mnemofy.output_manager', 'mnemofy.pipeline', 'mnemofy.resources', 'mnemofy.transcriber', 'mnemofy.tui.meeting_type_menu', 'mnemofy.tui.model_menu']
IMPORT_CHECK = r"(?<![\w.])(?:mnemofy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MNEMOFY_HELP = [
    "# mnemofy - مكتبة mnemofy للغة APL",
]

_MNEMOFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mnemofy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MNEMOFY_CONSTS:
        return MNEMOFY_CONSTS[word]
    if word in MNEMOFY_FUNCS:
        return MNEMOFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MNEMOFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MNEMOFY_TOKEN.sub(_mnemofy_replace, text)
