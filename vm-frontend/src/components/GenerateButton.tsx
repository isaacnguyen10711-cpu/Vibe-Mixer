type GenerateButtonProps = {
    onClick: () => void;
};

function GenerateButton(props: GenerateButtonProps) {
    return (
        <button
            type="button"
            className="inline-flex min-h-12 w-30 items-center justify-center rounded-xl border-2 border-violet-700 bg-violet-600 px-2 py-2 text-sm font-semibold leading-tight text-white transition-colors duration-200 hover:cursor-pointer hover:border-violet-800 hover:bg-violet-700 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-violet-600 active:scale-95 md:w-36 md:text-base lg:py-3 lg:w-44 lg:text-lg"
            onClick={props.onClick}
        >
            Generate Songs
        </button>
    );
}

export default GenerateButton;
